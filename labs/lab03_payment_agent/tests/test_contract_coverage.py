"""No-provider tests for explicit linked rules and complete action citations."""

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import pytest
from lab03_payment_agent.contract_coverage import (
    ACTION,
    ACTION_TEXT,
    ANCHOR,
    RESEARCH_CORPUS,
    action_claims_complete,
    select_context,
)
from lab03_payment_agent.domain import (
    Request,
    Result,
    apply_response,
    investigate,
    validate_sources,
)
from test_workshop import FakeBackend


def canonical():
    return {x["id"]: x for x in json.loads((Path(__file__).resolve().parents[1] / "data/research_contracts.json").read_text())}


def row(identifier, distance):
    item = canonical()[identifier]
    text = item["text"]
    return identifier, item["version"], text, hashlib.sha256(text.encode()).hexdigest(), distance


def context(rows=None, approved=None, corpus=RESEARCH_CORPUS):
    return select_context(rows if rows is not None else [row(ANCHOR, 0.459296), row(ACTION, 0.503884)],
                          canonical() if approved is None else approved,
                          corpus=corpus, threshold=0.502994, read_content=lambda x: x)


def test_exact_failed_run_boundary_expands_rule_without_widening_semantic_acceptance():
    selected, trace, count = context()
    assert len(selected) == 2 and count == 1
    assert selected[0].method == "vector"
    assert selected[1].method == "contract_dependency"
    assert selected[1].score == 0.503884
    assert not trace[1]["accepted"]
    assert trace[1]["selected_as_dependency"]
    assert trace[1]["dependency_anchor"] == ANCHOR


def test_negative_semantic_controls_do_not_gain_contract_context():
    selected, trace, count = context([row(ANCHOR, 0.65), row(ACTION, 0.64)])
    assert selected == [] and count == 0
    assert not any(x["accepted"] for x in trace)


def test_legacy_corpus_does_not_get_implicit_expansion():
    selected, _, count = context(corpus="synthetic-payments-03")
    assert len(selected) == 1 and count == 0


def test_missing_candidate_does_not_trigger_arbitrary_rule_lookup():
    selected, _, count = context([row(ANCHOR, 0.4)])
    assert len(selected) == 1 and count == 0


def test_rule_in_different_document_is_not_expanded():
    manifest = canonical()
    manifest[ACTION]["source_file"] = "contracts/another-version.md"
    selected, _, count = context(approved=manifest)
    assert len(selected) == 1 and count == 0


def test_tampered_linked_rule_is_rejected():
    altered = list(row(ACTION, 0.51))
    altered[2] = "Changed stored rule"
    with pytest.raises(ValueError, match="Stored evidence changed"):
        context([row(ANCHOR, 0.4), tuple(altered)])


def test_complete_action_is_required_in_actual_claims():
    selected, _, _ = context()
    sources = validate_sources(selected, "v2", RESEARCH_CORPUS)
    assert action_claims_complete([{"text": ACTION_TEXT, "evidence_ids": ["E2"]}], sources)
    assert not action_claims_complete([{"text": selected[0].chunk.content, "evidence_ids": ["E1"]}], sources)
    assert not action_claims_complete([{"text": ACTION_TEXT.split('. ')[0] + '.', "evidence_ids": ["E2"]}], sources)
    assert not action_claims_complete([{"text": ACTION_TEXT, "evidence_ids": ["E1"]}], sources)


def result_and_observations():
    selected, _, _ = context()
    result = Result()
    result.citations = validate_sources(selected, "v2", RESEARCH_CORPUS)
    request = Request("Investigate payment idempotency.", "PAY-104", "v2")
    _, observed = FakeBackend().run(request, {}, result.run_id)
    return result, request, observed


def test_escalation_with_only_comparison_quote_cannot_propose_case():
    result, request, observed = result_and_observations()
    response = {"finding": "ESCALATE", "claims": [{"text": result.citations[0]["excerpt"], "evidence_ids": ["E1"]}]}
    checked = apply_response(result, request, response, observed)
    assert checked.status == "insufficient_evidence" and checked.proposal is None


def test_escalation_with_complete_normative_quote_can_propose_case():
    result, request, observed = result_and_observations()
    response = {"finding": "ESCALATE", "claims": [{"text": ACTION_TEXT, "evidence_ids": ["E2"]}]}
    checked = apply_response(result, request, response, observed)
    assert checked.status == "answered" and checked.proposal["finding"] == "ESCALATE"


def test_absent_normative_rule_abstains_before_native_agent():
    backend = FakeBackend()
    backend.settings = SimpleNamespace(corpus_id=RESEARCH_CORPUS)
    backend.sources = context([row(ANCHOR, 0.4)])[0]
    result = investigate(backend, Request("Investigate payment idempotency.", "PAY-104", "v2"))
    assert result.status == "insufficient_evidence" and result.proposal is None
    assert backend.calls == 0


def test_identical_retry_with_its_own_policy_remains_answerable():
    from lab03_payment_agent.contract_coverage import SAME_ACTION

    backend = FakeBackend()
    backend.settings = SimpleNamespace(corpus_id=RESEARCH_CORPUS)
    backend.same = True
    backend.sources = context([row(SAME_ACTION, 0.1)])[0]
    result = investigate(backend, Request("Investigate payment idempotency.", "PAY-105", "v2"))
    assert result.status == "answered" and result.proposal is None
    assert result.answer.startswith("NO_DUPLICATE_EVIDENCE")
