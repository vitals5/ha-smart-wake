"""Unit tests for Smart Wake Config Flow and Options Flow."""
from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from tests.mock_ha import MockHomeAssistant

from custom_components.smart_wake.config_flow import (
    SmartWakeConfigFlow,
    SmartWakeOptionsFlowHandler,
)
from custom_components.smart_wake.const import (
    CONF_DAYS,
    CONF_ENABLED,
    CONF_NAME,
    CONF_PRE_ALARM_ENABLED,
    CONF_TIME,
    DOMAIN,
)


class TestSmartWakeConfigFlow(unittest.IsolatedAsyncioTestCase):
    """Test Smart Wake configuration flows."""

    async def asyncSetUp(self) -> None:
        """Set up test environment."""
        self.hass = MockHomeAssistant()

    async def test_config_flow_user_step_init(self) -> None:
        """Test initial form rendering."""
        flow = SmartWakeConfigFlow()
        flow.hass = self.hass

        result = await flow.async_step_user()
        self.assertEqual(result["type"], "form")
        self.assertEqual(result["step_id"], "user")

    async def test_config_flow_user_step_success(self) -> None:
        """Test successful entry creation."""
        flow = SmartWakeConfigFlow()
        flow.hass = self.hass

        user_input = {
            CONF_NAME: "Wecker Schlafzimmer",
            CONF_TIME: "06:30",
            CONF_ENABLED: True,
            CONF_DAYS: ["mon", "tue", "wed", "thu", "fri"],
        }
        result = await flow.async_step_user(user_input)
        self.assertEqual(result["type"], "create_entry")
        self.assertEqual(result["title"], "Wecker Schlafzimmer")
        self.assertEqual(result["data"][CONF_TIME], "06:30")

    async def test_config_flow_duplicate_name_error(self) -> None:
        """Test error when alarm with same name exists."""
        flow = SmartWakeConfigFlow()
        flow.hass = self.hass

        existing = MagicMock()
        existing.data = {CONF_NAME: "Wecker Schlafzimmer"}
        flow._async_current_entries = MagicMock(return_value=[existing])

        user_input = {
            CONF_NAME: "Wecker Schlafzimmer",
            CONF_TIME: "07:00",
            CONF_ENABLED: True,
            CONF_DAYS: ["mon"],
        }
        result = await flow.async_step_user(user_input)
        self.assertEqual(result["type"], "form")
        self.assertIn("already_configured", result["errors"]["base"])

    async def test_options_flow_navigation(self) -> None:
        """Test options flow menu and steps."""
        entry = MagicMock()
        entry.data = {
            CONF_NAME: "Wecker Büro",
            CONF_TIME: "08:00",
            CONF_DAYS: ["mon", "wed"],
        }
        entry.options = {}

        flow = SmartWakeOptionsFlowHandler(entry)
        flow.hass = self.hass

        # Menu step
        menu_res = await flow.async_step_init()
        self.assertEqual(menu_res["type"], "menu")
        self.assertIn("schedule", menu_res["menu_options"])
        self.assertIn("phase1_pre_alarm", menu_res["menu_options"])

        # Schedule step form
        sched_res = await flow.async_step_schedule()
        self.assertEqual(sched_res["type"], "form")

        # Phase 1 step form
        p1_res = await flow.async_step_phase1_pre_alarm()
        self.assertEqual(p1_res["type"], "form")

        # Save phase 1
        p1_save = await flow.async_step_phase1_pre_alarm({CONF_PRE_ALARM_ENABLED: False})
        self.assertEqual(p1_save["type"], "create_entry")
        self.assertFalse(flow._options[CONF_PRE_ALARM_ENABLED])

    async def test_options_flow_readonly_property_init(self) -> None:
        """Test options flow instantiation when config_entry is a read-only property."""
        class MockModernOptionsFlow(SmartWakeOptionsFlowHandler):
            @property
            def config_entry(self):
                mock_entry = MagicMock()
                mock_entry.data = {CONF_NAME: "Modern Wecker", CONF_TIME: "07:00"}
                mock_entry.options = {}
                return mock_entry

        # Instantiation without passing config_entry (or passing it) must not trigger AttributeError
        flow = MockModernOptionsFlow()
        flow.hass = self.hass

        menu_res = await flow.async_step_init()
        self.assertEqual(menu_res["type"], "menu")
        self.assertEqual(flow._options[CONF_TIME], "07:00")

        # Also when instantiated with entry argument
        flow2 = MockModernOptionsFlow(MagicMock(data={CONF_TIME: "09:00"}, options={}))
        self.assertEqual(flow2._options[CONF_TIME], "09:00")

    async def test_language_defaults_en_and_de(self) -> None:
        """Test English is default unless Home Assistant language is German."""
        from custom_components.smart_wake.config_flow import (
            is_de_lang,
            get_weekday_options,
            get_calendar_behavior_options,
            get_alarm_source_mode_options,
        )

        # 1. When hass has no language or 'en', it should be English
        self.hass.config = MagicMock()
        self.hass.config.language = "en"
        self.assertFalse(is_de_lang(self.hass))

        flow_en = SmartWakeConfigFlow()
        flow_en.hass = self.hass
        # Submit without CONF_NAME so it falls back to default_name
        res_en = await flow_en.async_step_user({
            CONF_TIME: "07:00",
            CONF_ENABLED: True,
            CONF_DAYS: ["mon"],
        })
        self.assertEqual(res_en["title"], "Bedroom Alarm")

        # Check options for en
        weekdays_en = get_weekday_options(False)
        self.assertIn("Mon", weekdays_en[0]["label"])
        cal_en = get_calendar_behavior_options(False)
        self.assertIn("Disabled", cal_en[0]["label"])
        src_en = get_alarm_source_mode_options(False)
        self.assertIn("Phone alarm has priority", src_en[0]["label"])

        # 2. When hass language is German ('de' or 'de-DE')
        self.hass.config.language = "de"
        self.assertTrue(is_de_lang(self.hass))

        flow_de = SmartWakeConfigFlow()
        flow_de.hass = self.hass
        # Submit without CONF_NAME so it falls back to default_name
        res_de = await flow_de.async_step_user({
            CONF_TIME: "07:00",
            CONF_ENABLED: True,
            CONF_DAYS: ["mon"],
        })
        self.assertEqual(res_de["title"], "Wecker Schlafzimmer")

        # Check options for de
        weekdays_de = get_weekday_options(True)
        self.assertIn("Mo", weekdays_de[0]["label"])
        cal_de = get_calendar_behavior_options(True)
        self.assertIn("Deaktiviert", cal_de[0]["label"])
        src_de = get_alarm_source_mode_options(True)
        self.assertIn("Handy-Wecker hat Vorrang", src_de[0]["label"])

    async def test_all_options_flow_steps_and_none_safety(self) -> None:
        """Test all OptionsFlow steps render in de/en and tolerate None values safely."""
        from custom_components.smart_wake.config_flow import _opt_bool, _opt_float, _opt_int

        self.assertEqual(_opt_int({"k": 0}, "k", 15), 0)
        self.assertEqual(_opt_int({"k": None}, "k", 15), 15)
        self.assertEqual(_opt_int({"k": ""}, "k", 15), 15)
        self.assertEqual(_opt_float({"k": 0.0}, "k", 1.5), 0.0)
        self.assertEqual(_opt_float({"k": None}, "k", 1.5), 1.5)
        self.assertFalse(_opt_bool({"k": False}, "k", True))
        self.assertTrue(_opt_bool({"k": None}, "k", True))

        steps = [
            ("schedule", "async_step_schedule"),
            ("conditions", "async_step_conditions"),
            ("phase1_pre_alarm", "async_step_phase1_pre_alarm"),
            ("phase2_main_alarm", "async_step_phase2_main_alarm"),
            ("phase3_escalation", "async_step_phase3_escalation"),
            ("snooze_dismiss", "async_step_snooze_dismiss"),
        ]

        self.hass.config = MagicMock()
        for lang in ("de", "en"):
            self.hass.config.language = lang
            entry = MagicMock()
            entry.data = {CONF_NAME: "Test Alarm", CONF_TIME: "06:30"}
            entry.options = {}
            flow = SmartWakeOptionsFlowHandler(entry)
            flow.hass = self.hass
            for step_id, method_name in steps:
                res = await getattr(flow, method_name)()
                self.assertEqual(res["type"], "form", f"Failed step {step_id} for {lang}")
                self.assertEqual(res["step_id"], step_id)

        # Verify None values stored by side-panel do not trigger TypeError/NameError
        none_entry = MagicMock()
        none_entry.data = {CONF_NAME: "Panel Alarm", CONF_TIME: None, CONF_DAYS: None}
        none_entry.options = {
            "main_tts_delay": None,
            "main_audio_content_id": None,
            "main_tts_message": None,
            "main_media_player_entities": None,
            "main_tts_volume": None,
            "main_audio_fade_duration": None,
            "main_audio_target_volume": None,
            "escalation_volume_fade_duration": None,
            "escalation_delay": None,
            "escalation_volume": None,
            "person_entities": None,
            "snooze_button_event": None,
            "dismiss_button_event": None,
        }
        flow_none = SmartWakeOptionsFlowHandler(none_entry)
        flow_none.hass = self.hass
        for step_id, method_name in steps:
            res = await getattr(flow_none, method_name)()
            self.assertEqual(res["type"], "form", f"None safety failed in {step_id}")
            self.assertEqual(res["step_id"], step_id)

        # Verify submitting phase2_main_alarm with main_tts_delay=0 succeeds and preserves 0
        submit_res = await flow_none.async_step_phase2_main_alarm(
            {"main_tts_enabled": True, "main_tts_delay": 0}
        )
        self.assertEqual(submit_res["type"], "create_entry")
        self.assertEqual(submit_res["data"]["main_tts_delay"], 0)
        self.assertTrue(submit_res["data"]["main_tts_enabled"])


if __name__ == "__main__":
    unittest.main()
