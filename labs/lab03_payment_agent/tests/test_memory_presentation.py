"""Display translation preserves evidence and refuses unknown or changed memories."""

from copy import deepcopy
from unittest.mock import MagicMock

import pytest

from lab03_payment_agent.domain import RULE
from lab03_payment_agent.memory_presentation import SEED_ORIGINAL, SEED_SPANISH, memory_view


def seed():
    return {"identifier": "seed-idempotency", "version": "v2", "source_run": "seed",
            "approved": True, "content": SEED_ORIGINAL}


def test_exact_seed_uses_reviewed_spanish_without_mutating_evidence():
    item = seed()
    before = deepcopy(item)
    view = memory_view(item)
    assert SEED_ORIGINAL == RULE
    assert view == {"display_text": SEED_SPANISH, "original_text": RULE, "translated": True}
    assert item == before


@pytest.mark.parametrize("field,value", [
    ("identifier", "other-memory"), ("version", "v1"), ("source_run", "new-run"),
    ("approved", False), ("content", "Changed stored instruction"),
])
def test_unknown_or_revised_memory_keeps_original_text(field, value):
    item = seed()
    item[field] = value
    view = memory_view(item)
    assert not view["translated"]
    assert view["display_text"] == item["content"]
    assert view["original_text"] == item["content"]


def test_panel_keeps_english_original_in_collapsed_expander(monkeypatch):
    from lab03_payment_agent import ui_panels

    ui = MagicMock()
    monkeypatch.setattr(ui_panels, "st", ui)
    item = seed()
    before = deepcopy(item)
    ui_panels.render_memory(item)
    ui.expander.assert_called_once_with("Ver texto original en inglés", expanded=False)
    assert [call.args[0] for call in ui.write.call_args_list] == [SEED_SPANISH, SEED_ORIGINAL]
    assert item == before
