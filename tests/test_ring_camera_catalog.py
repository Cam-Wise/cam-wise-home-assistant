"""Ring picker hints must not remove authorizations or hide ambiguous sources."""
from unittest.mock import AsyncMock

import pytest
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.setup import async_setup_component


@pytest.mark.parametrize("recording_count", [0, 1, 2])
async def test_ring_picker_keeps_permissions_and_only_hides_unambiguous_duplicate(
    hass, entry, api, monkeypatch, recording_count
):
    await async_setup_component(hass, "http", {})
    hass.config_entries.async_update_entry(
        entry, data={**entry.data, "pairing_token": "synthetic-ring-catalog-token"}
    )
    original_data, original_options = dict(entry.data), dict(entry.options)
    device = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={("ring", "synthetic-doorbell")}
    )
    registry = er.async_get(hass)
    live = registry.async_get_or_create(
        "camera", "ring", "synthetic-live", config_entry=entry, device_id=device.id
    )
    hass.states.async_set(live.entity_id, "idle")
    sources = []
    for index in range(recording_count):
        row = registry.async_get_or_create(
            "camera", "ring", f"synthetic-recording-{index}", config_entry=entry,
            device_id=device.id, translation_key="last_recording",
        )
        hass.states.async_set(row.entity_id, "idle")
        sources.append(row.entity_id)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    report = AsyncMock()
    monkeypatch.setattr(entry.runtime_data.client, "async_report_integration_status", report)
    await entry.runtime_data.events.async_report_status()
    catalog = {row["entity_id"]: row for row in report.call_args.args[0]["camera_catalog"]}
    assert catalog[live.entity_id]["hide_from_camera_picker"] == (recording_count == 1)
    assert all(not catalog[source]["hide_from_camera_picker"] for source in sources)
    assert entry.data == original_data
    assert entry.options == original_options
    assert await hass.config_entries.async_reload(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.data == original_data
    assert entry.options == original_options
