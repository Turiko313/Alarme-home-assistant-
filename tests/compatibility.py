"""Run a small offline check against Home Assistant Core without the pytest plugin."""

import asyncio
from types import SimpleNamespace
from unittest.mock import Mock, patch

from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util

from custom_components.alarme_personnalisee import (
    alarm_control_panel as panel,
)
from custom_components.alarme_personnalisee import (
    button,
    config_flow,
    number,
    sensor,
    switch,
)


async def main() -> None:
    """Check imports and an isolated transition with no device or network services."""
    assert all((button, config_flow, number, sensor, switch))
    entry = SimpleNamespace(
        entry_id="test", options={}, add_update_listener=Mock(), title="Demo"
    )
    hass = Mock(spec=HomeAssistant)
    hass.bus = Mock()
    alarm = panel.AlarmePersonnaliseeEntity(hass, entry)
    alarm.entity_id = "alarm_control_panel.demo"
    with patch.object(alarm, "_write_state"), patch.object(panel, "async_call_later"):
        await alarm.async_alarm_arm_home()
        deadline = alarm.extra_state_attributes["transition_end"]
        await alarm.async_alarm_arm_away()
        assert alarm.extra_state_attributes["transition_end"] == deadline
        alarm._finish_arming(dt_util.utcnow())
        assert alarm.alarm_state == "armed_away"
        assert "transition_end" not in alarm.extra_state_attributes
        await alarm.async_alarm_disarm()
        assert alarm.alarm_state == "disarmed"


if __name__ == "__main__":
    asyncio.run(main())
