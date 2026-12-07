import asyncio
from unittest.mock import AsyncMock, MagicMock

import pytest
from src.api import server
from src.core.mas_lab import SCENARIOS, demonstrate


@pytest.mark.parametrize("scenario", list(SCENARIOS))
def test_lab_endpoint_scenario(scenario):
    data = asyncio.run(server.mas_lab(scenario=scenario, perturbation=0.01))
    assert data["synthetic"] is True
    assert len(data["baseline"]["history"]) == 4
    assert 0 <= data["baseline"]["collective"] <= 1
    assert 0 <= data["comparison"]["collective"] <= 1
    assert data == demonstrate(scenario, 0.01)


def test_lab_unknown_scenario():
    from fastapi import HTTPException
    with pytest.raises(HTTPException) as exc:
        asyncio.run(server.mas_lab(scenario="unknown", perturbation=0.01))
    assert exc.value.status_code == 400


def test_scan_endpoint_disables_external_notifications(monkeypatch):
    scanner = MagicMock()
    scanner.run_full_scan_cycle = AsyncMock(return_value={})
    monkeypatch.setattr(server, "scanner", scanner)
    monkeypatch.setattr(server, "_enrich_state_with_ledgers", lambda state: state)
    asyncio.run(server.trigger_live_scan(fetch_live=True, send_telegram=True))
    scanner.run_full_scan_cycle.assert_awaited_once_with(
        fetch_live=True, use_llm_debate=False, send_telegram=False
    )
