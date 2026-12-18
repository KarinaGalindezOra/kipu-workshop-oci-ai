"""Explicit linked-rule context and normative citation coverage for the research edition."""

import hashlib
import math

from lab02_contract_rag.models import RetrievedEvidence

RESEARCH_CORPUS = "synthetic-payments-research-03"
ANCHOR = "ws3r-v2-payload-evidence"
ACTION = "ws3r-v2-different-payload"
ACTION_TEXT = (
    "A repeated idempotency key with a different payload must be rejected. "
    "Preserve the original request identifier and escalate for investigation."
)
SAME_ACTION = "ws3r-v2-same-payload"
SAME_ACTION_TEXT = "A repeated key with the same payload refers to the original request and must not create another payment."
MISSING_RULE = "The required contractual action clause is missing. No case was proposed."
MISSING_ACTION_CITATION = "The escalation action lacks complete contractual citations. No case was proposed."


def select_context(rows, canonical, *, corpus, threshold, read_content):
    """Keep semantic threshold intact; explicitly link one rule only from a valid anchor.

    The linked rule must already be in the same three SQL candidates, same approved
    document/version and scope. It is not reported as passing the vector threshold.
    No extra embedding, wider top-k, arbitrary lookup or hidden score adjustment.
    """
    from .domain import chunk

    selected, trace = [], []
    by_id = {}
    for identifier, version, content, content_hash, distance in rows:
        if not math.isfinite(distance) or not 0 <= distance <= 2:
            raise ValueError("Invalid retrieval distance")
        if identifier in by_id:
            raise ValueError("Duplicate contractual candidate")
        by_id[identifier] = (version, content, content_hash, distance)
        trace.append({"chunk_id": identifier, "version": version, "distance": distance,
                      "accepted": distance <= threshold})

    def checked(identifier, method):
        version, content, content_hash, distance = by_id[identifier]
        approved = canonical.get(identifier)
        item = chunk(identifier, version, read_content(content), corpus_id=corpus, metadata=approved)
        if (not approved or approved["text"] != item.content or approved["version"] != version
                or item.content_hash != content_hash):
            raise ValueError("Stored evidence changed")
        return RetrievedEvidence(item, distance, method, "cosine_distance")

    for identifier, (_, _, _, distance) in by_id.items():
        if distance <= threshold:
            selected.append(checked(identifier, "vector"))
    selected_ids = {item.chunk.chunk_id for item in selected}
    linked_count = 0
    if corpus == RESEARCH_CORPUS and ANCHOR in selected_ids and ACTION not in selected_ids and ACTION in by_id:
        anchor, action = canonical[ANCHOR], canonical.get(ACTION)
        if (action and anchor["version"] == action["version"] == "v2"
                and anchor.get("source_file")
                and anchor["source_file"] == action.get("source_file")
                and action["text"] == ACTION_TEXT):
            selected.append(checked(ACTION, "contract_dependency"))
            linked_count = 1
            for entry in trace:
                if entry["chunk_id"] == ACTION:
                    entry["selected_as_dependency"] = True
                    entry["dependency_anchor"] = ANCHOR
    return selected, trace, linked_count


def action_source_available(sources):
    return any(
        item.get("chunk_id") == ACTION and item.get("contract_version") == "v2"
        and item.get("corpus_id") == RESEARCH_CORPUS
        and item.get("content") == ACTION_TEXT and item.get("excerpt") == ACTION_TEXT
        and item.get("content_hash") == hashlib.sha256(ACTION_TEXT.encode()).hexdigest()
        for item in sources
    )


def policy_source_available(sources):
    """Allow either valid idempotency policy before tools reveal the actual payment facts."""
    return action_source_available(sources) or any(
        item.get("chunk_id") == SAME_ACTION and item.get("contract_version") == "v2"
        and item.get("corpus_id") == RESEARCH_CORPUS
        and item.get("content") == SAME_ACTION_TEXT and item.get("excerpt") == SAME_ACTION_TEXT
        and item.get("content_hash") == hashlib.sha256(SAME_ACTION_TEXT.encode()).hexdigest()
        for item in sources
    )


def action_claims_complete(claims, sources):
    """Require both complete action sentences, literally cited from the correct rule."""
    from .domain import exact_sentence_span

    if not action_source_available(sources):
        return False
    rule_ids = {s["evidence_id"] for s in sources if s["chunk_id"] == ACTION}
    texts = [c.get("text", "") for c in claims
             if rule_ids.intersection(c.get("evidence_ids", []))
             and exact_sentence_span(c.get("text", ""), ACTION_TEXT)]
    sentences = ACTION_TEXT.split(". ")
    sentences[0] += "."
    return all(any(sentence in text for text in texts) for sentence in sentences)
