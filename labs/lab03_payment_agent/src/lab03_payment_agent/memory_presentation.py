"""Reviewed display-only translation for the exact approved workshop seed memory."""

SEED_ORIGINAL = (
    "For payment idempotency, reject a repeated request with a different payload; "
    "preserve the original request identifier and escalate for investigation."
)
SEED_SPANISH = (
    "Para la idempotencia de pagos, rechaza una solicitud repetida con contenido diferente; "
    "conserva el identificador de la solicitud original y escala el caso para investigación."
)


def memory_view(item):
    """Return a new view; never replace stored content or translate unknown revisions."""
    original = item["content"]
    translated = (
        item.get("identifier") == "seed-idempotency"
        and item.get("version") == "v2"
        and item.get("source_run") == "seed"
        and item.get("approved") is True
        and original == SEED_ORIGINAL
    )
    return {
        "display_text": SEED_SPANISH if translated else original,
        "original_text": original,
        "translated": translated,
    }
