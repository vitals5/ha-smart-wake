"""Config flow and Options flow for Smart Wake."""
from __future__ import annotations

import logging
from typing import Any

try:
    from homeassistant import config_entries
    from homeassistant.core import callback
    from homeassistant.data_entry_flow import FlowResult
    from homeassistant.helpers.selector import (
        BooleanSelector,
        EntitySelector,
        EntitySelectorConfig,
        NumberSelector,
        NumberSelectorConfig,
        NumberSelectorMode,
        SelectOptionDict,
        SelectSelector,
        SelectSelectorConfig,
        SelectSelectorMode,
        TextSelector,
        TextSelectorConfig,
        TimeSelector,
    )
except Exception:
    class config_entries:
        class ConfigFlow:
            def __init_subclass__(cls, domain=None, **kwargs):
                super().__init_subclass__()
                cls.domain = domain
            def _async_current_entries(self):
                return []
            def async_create_entry(self, title, data):
                return {"type": "create_entry", "title": title, "data": data}
            def async_show_form(self, step_id, data_schema, errors=None):
                return {"type": "form", "step_id": step_id, "data_schema": data_schema, "errors": errors or {}}
            def async_show_menu(self, step_id, menu_options):
                return {"type": "menu", "step_id": step_id, "menu_options": menu_options}

        class OptionsFlow:
            def __init__(self, entry=None):
                self._config_entry = entry

            @property
            def config_entry(self):
                return getattr(self, "_config_entry", None)
            def async_create_entry(self, title, data):
                return {"type": "create_entry", "title": title, "data": data}
            def async_show_form(self, step_id, data_schema, errors=None):
                return {"type": "form", "step_id": step_id, "data_schema": data_schema, "errors": errors or {}}
            def async_show_menu(self, step_id, menu_options):
                return {"type": "menu", "step_id": step_id, "menu_options": menu_options}

        class ConfigEntry:
            pass
    FlowResult = Any
    def callback(func: Any) -> Any:
        return func
    BooleanSelector = None
    EntitySelector = None
    EntitySelectorConfig = None
    NumberSelector = None
    NumberSelectorConfig = None
    NumberSelectorMode = None
    SelectOptionDict = None
    SelectSelector = None
    SelectSelectorConfig = None
    SelectSelectorMode = None
    TextSelector = None
    TextSelectorConfig = None
    TimeSelector = None

try:
    import voluptuous as vol
except ImportError:
    class vol:  # type: ignore
        @staticmethod
        def Schema(s: Any) -> Any:
            return s
        @staticmethod
        def Required(k: Any, **kwargs: Any) -> Any:
            return k
        @staticmethod
        def Optional(k: Any, **kwargs: Any) -> Any:
            return k
        @staticmethod
        def Coerce(t: Any) -> Any:
            return t
        @staticmethod
        def All(*args: Any) -> Any:
            return args[0]
        @staticmethod
        def Range(**kwargs: Any) -> Any:
            return lambda x: x
        @staticmethod
        def In(l: Any) -> Any:
            return lambda x: x

from .const import (
    CALENDAR_BEHAVIOR_NONE,
    CALENDAR_BEHAVIOR_ONLY_IF_EVENT,
    CALENDAR_BEHAVIOR_SKIP_IF_EVENT,
    CONF_CALENDAR_BEHAVIOR,
    CONF_CALENDAR_ENTITY,
    CONF_DAYS,
    CONF_DISMISS_BUTTON_ENTITY,
    CONF_DISMISS_BUTTON_EVENT,
    CONF_DISMISS_INPUT_BOOLEAN,
    CONF_DISMISS_MOTION_ENTITIES,
    CONF_DISMISS_NFC_TAGS,
    CONF_DISMISS_POWER_SENSOR,
    CONF_DISMISS_POWER_THRESHOLD,
    CONF_ENABLED,
    CONF_ESCALATION_COVER_ENTITIES,
    CONF_ESCALATION_COVER_POSITION,
    CONF_ESCALATION_DELAY,
    CONF_ESCALATION_ENABLED,
    CONF_ESCALATION_LIGHT_BRIGHTNESS,
    CONF_ESCALATION_LIGHT_COLD_WHITE,
    CONF_ESCALATION_LIGHT_ENTITIES,
    CONF_ESCALATION_SCRIPT_ENTITY,
    CONF_ESCALATION_VOLUME,
    CONF_ESCALATION_VOLUME_FADE_DURATION,
    CONF_MAIN_AUDIO_CONTENT_ID,
    CONF_MAIN_AUDIO_CONTENT_TYPE,
    CONF_MAIN_AUDIO_FADE_DURATION,
    CONF_MAIN_AUDIO_FADE_IN,
    CONF_MAIN_AUDIO_TARGET_VOLUME,
    CONF_MAIN_MEDIA_PLAYER_ENTITIES,
    CONF_MAIN_SCRIPT_ENTITY,
    CONF_MAIN_TTS_DELAY,
    CONF_MAIN_TTS_ENGINE,
    CONF_MAIN_TTS_ENABLED,
    CONF_MAIN_TTS_MEDIA_PLAYER,
    CONF_MAIN_TTS_MESSAGE,
    CONF_MAIN_TTS_VOLUME,
    CONF_MAX_SNOOZE_COUNT,
    CONF_MOBILE_ALARM_ENTITY,
    CONF_ALARM_SOURCE_MODE,
    CONF_NAME,
    CONF_PERSON_ENTITIES,
    CONF_PERSON_HOME_REQUIRED,
    CONF_PRE_ALARM_COVER_ENTITIES,
    CONF_PRE_ALARM_COVER_POSITION,
    CONF_PRE_ALARM_DURATION,
    CONF_PRE_ALARM_ENABLED,
    CONF_PRE_ALARM_LIGHT_END_BRIGHTNESS,
    CONF_PRE_ALARM_LIGHT_ENTITIES,
    CONF_PRE_ALARM_LIGHT_START_BRIGHTNESS,
    CONF_PRE_ALARM_SCRIPT_ENTITY,
    CONF_SLEEP_STAGE_ENTITY,
    CONF_SLEEP_STAGE_VALUES,
    CONF_SLEEP_STAGE_WINDOW,
    CONF_SNOOZE_BUTTON_ENTITY,
    CONF_SNOOZE_BUTTON_EVENT,
    CONF_SNOOZE_DURATION,
    CONF_TIME,
    CONF_WEATHER_RAIN_ENTITY,
    CONF_WEATHER_RAIN_OFFSET,
    CONF_WEATHER_TEMP_ENTITY,
    CONF_WEATHER_TEMP_OFFSET,
    CONF_WEATHER_TEMP_THRESHOLD,
    CONF_WORKDAY_ENTITY,
    CONF_WORKDAY_ONLY,
    DEFAULT_DAYS,
    DEFAULT_DISMISS_POWER_THRESHOLD,
    DEFAULT_ESCALATION_COVER_POSITION,
    DEFAULT_ESCALATION_DELAY,
    DEFAULT_ESCALATION_ENABLED,
    DEFAULT_ESCALATION_LIGHT_BRIGHTNESS,
    DEFAULT_ESCALATION_LIGHT_COLD_WHITE,
    DEFAULT_ESCALATION_VOLUME,
    DEFAULT_ESCALATION_VOLUME_FADE_DURATION,
    DEFAULT_MAIN_AUDIO_CONTENT_TYPE,
    DEFAULT_MAIN_AUDIO_FADE_DURATION,
    DEFAULT_MAIN_AUDIO_FADE_IN,
    DEFAULT_MAIN_AUDIO_TARGET_VOLUME,
    DEFAULT_MAIN_TTS_DELAY,
    DEFAULT_MAIN_TTS_ENABLED,
    DEFAULT_MAIN_TTS_MESSAGE,
    DEFAULT_MAIN_TTS_MESSAGE_DE,
    DEFAULT_MAIN_TTS_MESSAGE_EN,
    DEFAULT_MAIN_TTS_VOLUME,
    DEFAULT_MAX_SNOOZE_COUNT,
    DEFAULT_NAME,
    DEFAULT_PERSON_HOME_REQUIRED,
    DEFAULT_PRE_ALARM_COVER_POSITION,
    DEFAULT_PRE_ALARM_DURATION,
    DEFAULT_PRE_ALARM_ENABLED,
    DEFAULT_PRE_ALARM_LIGHT_END_BRIGHTNESS,
    DEFAULT_PRE_ALARM_LIGHT_START_BRIGHTNESS,
    DEFAULT_SLEEP_STAGE_VALUES,
    DEFAULT_SLEEP_STAGE_WINDOW,
    DEFAULT_SNOOZE_DURATION,
    DEFAULT_TIME,
    DEFAULT_WEATHER_RAIN_OFFSET,
    DEFAULT_WEATHER_TEMP_OFFSET,
    DEFAULT_WEATHER_TEMP_THRESHOLD,
    DEFAULT_WORKDAY_ONLY,
    ALARM_SOURCE_MOBILE_PRIORITY,
    ALARM_SOURCE_EARLIEST,
    ALARM_SOURCE_MOBILE_ONLY,
    ALARM_SOURCE_FIXED_ONLY,
    DEFAULT_ALARM_SOURCE_MODE,
    DOMAIN,
    WEEKDAY_NAMES_DE,
    WEEKDAY_NAMES_EN,
    WEEKDAYS,
)

_LOGGER = logging.getLogger(__name__)


def is_de_lang(hass: Any) -> bool:
    """Return True if Home Assistant language is German."""
    lang = getattr(getattr(hass, "config", None), "language", "en") if hass else "en"
    return bool(str(lang).lower().startswith("de"))


def _opt_int(options: dict[str, Any], key: str, default: int) -> int:
    """Read an integer option safely, preserving 0 and falling back on None/empty."""
    val = options.get(key)
    if val is None or val == "":
        return int(default)
    try:
        return int(val)
    except (ValueError, TypeError):
        return int(default)


def _opt_float(options: dict[str, Any], key: str, default: float) -> float:
    """Read a float option safely, preserving 0.0 and falling back on None/empty."""
    val = options.get(key)
    if val is None or val == "":
        return float(default)
    try:
        return float(val)
    except (ValueError, TypeError):
        return float(default)


def _opt_bool(options: dict[str, Any], key: str, default: bool) -> bool:
    """Read a boolean option safely, falling back on None."""
    val = options.get(key)
    return bool(default if val is None else val)


def get_weekday_options(is_de: bool) -> list[dict[str, str]]:
    names = WEEKDAY_NAMES_DE if is_de else WEEKDAY_NAMES_EN
    return [
        {"value": code, "label": f"{names.get(code, code)} ({code.capitalize()})"}
        for code in WEEKDAYS
    ]


def get_calendar_behavior_options(is_de: bool) -> list[dict[str, str]]:
    if is_de:
        return [
            {"value": CALENDAR_BEHAVIOR_NONE, "label": "Deaktiviert (Immer wecken)"},
            {"value": CALENDAR_BEHAVIOR_ONLY_IF_EVENT, "label": "Nur wecken wenn Termin aktiv ist"},
            {"value": CALENDAR_BEHAVIOR_SKIP_IF_EVENT, "label": "Wecker überspringen wenn Termin aktiv ist (Urlaub/Ferien)"},
        ]
    return [
        {"value": CALENDAR_BEHAVIOR_NONE, "label": "Disabled (Always ring)"},
        {"value": CALENDAR_BEHAVIOR_ONLY_IF_EVENT, "label": "Only ring if calendar event is active"},
        {"value": CALENDAR_BEHAVIOR_SKIP_IF_EVENT, "label": "Skip alarm if calendar event is active (vacation/holiday)"},
    ]


def get_alarm_source_mode_options(is_de: bool) -> list[dict[str, str]]:
    if is_de:
        return [
            {"value": ALARM_SOURCE_MOBILE_PRIORITY, "label": "Handy-Wecker hat Vorrang, feste Zeit nur als Fallback (empfohlen)"},
            {"value": ALARM_SOURCE_EARLIEST, "label": "Beide aktiv – wer zuerst kommt, gewinnt"},
            {"value": ALARM_SOURCE_MOBILE_ONLY, "label": "Nur Handy-Wecker"},
            {"value": ALARM_SOURCE_FIXED_ONLY, "label": "Nur feste Weckzeit"},
        ]
    return [
        {"value": ALARM_SOURCE_MOBILE_PRIORITY, "label": "Phone alarm has priority, fixed time fallback (recommended)"},
        {"value": ALARM_SOURCE_EARLIEST, "label": "Both active – earliest alarm wins"},
        {"value": ALARM_SOURCE_MOBILE_ONLY, "label": "Phone alarm only"},
        {"value": ALARM_SOURCE_FIXED_ONLY, "label": "Fixed alarm time only"},
    ]


# Backward compatible aliases
WEEKDAY_OPTIONS = get_weekday_options(False)
CALENDAR_BEHAVIOR_OPTIONS = get_calendar_behavior_options(False)
ALARM_SOURCE_MODE_OPTIONS = get_alarm_source_mode_options(False)


class SmartWakeConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Smart Wake."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Handle the initial setup step."""
        errors: dict[str, str] = {}
        is_de = is_de_lang(self.hass)
        default_name = "Wecker Schlafzimmer" if is_de else "Bedroom Alarm"

        if user_input is not None:
            name = user_input.get(CONF_NAME, default_name).strip()
            if not name:
                errors["base"] = "invalid_name"
            else:
                # Check for duplicate names
                for entry in self._async_current_entries():
                    if entry.data.get(CONF_NAME, "").lower() == name.lower():
                        errors["base"] = "already_configured"
                        break

            if not errors:
                return self.async_create_entry(
                    title=name,
                    data=user_input,
                )

        schema = vol.Schema(
            {
                vol.Required(CONF_NAME, default=default_name): str,
                vol.Required(CONF_TIME, default=DEFAULT_TIME): str,
                vol.Required(CONF_ENABLED, default=True): bool,
                vol.Required(CONF_DAYS, default=DEFAULT_DAYS): SelectSelector(
                    SelectSelectorConfig(
                        options=get_weekday_options(is_de),
                        multiple=True,
                        mode=SelectSelectorMode.LIST,
                    )
                ) if SelectSelector else vol.All(cv.ensure_list, [vol.In(WEEKDAYS)])
                if "cv" in globals() else list,
            }
        )

        return self.async_show_form(
            step_id="user",
            data_schema=schema,
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> config_entries.OptionsFlow:
        """Create the options flow handler."""
        return SmartWakeOptionsFlowHandler(config_entry)


class SmartWakeOptionsFlowHandler(config_entries.OptionsFlow):
    """Handle options flow for detailed Smart Wake alarm configuration."""

    def __init__(self, config_entry: config_entries.ConfigEntry | None = None) -> None:
        """Initialize options flow."""
        self._config_entry = config_entry
        self._options: dict[str, Any] = {}
        if config_entry is not None:
            self._options = dict(config_entry.options or config_entry.data)

    def _init_options(self) -> None:
        """Initialize options dictionary from config entry if not already set."""
        if not self._options:
            entry = self._config_entry
            if entry is None:
                try:
                    entry = self.config_entry
                except Exception:
                    entry = None
            if entry is not None:
                self._options = dict(entry.options or entry.data)

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Display options navigation menu."""
        self._init_options()
        return self.async_show_menu(
            step_id="init",
            menu_options=[
                "schedule",
                "conditions",
                "phase1_pre_alarm",
                "phase2_main_alarm",
                "phase3_escalation",
                "snooze_dismiss",
            ],
        )

    # 1. Schedule & Calendar
    async def async_step_schedule(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure scheduling, workdays and calendar filters."""
        self._init_options()
        if user_input is not None:
            self._options.update(user_input)
            return self.async_create_entry(title="", data=self._options)

        is_de = is_de_lang(self.hass)
        schema = vol.Schema(
            {
                vol.Required(
                    CONF_TIME, default=self._options.get(CONF_TIME) or DEFAULT_TIME
                ): str,
                vol.Required(
                    CONF_DAYS, default=self._options.get(CONF_DAYS) or DEFAULT_DAYS
                ): SelectSelector(
                    SelectSelectorConfig(
                        options=get_weekday_options(is_de),
                        multiple=True,
                        mode=SelectSelectorMode.LIST,
                    )
                ) if SelectSelector else list,
                vol.Optional(
                    CONF_MOBILE_ALARM_ENTITY,
                    description={"suggested_value": self._options.get(CONF_MOBILE_ALARM_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain=["sensor", "input_datetime"])
                ) if EntitySelector else str,
                vol.Required(
                    CONF_ALARM_SOURCE_MODE,
                    default=self._options.get(CONF_ALARM_SOURCE_MODE)
                    or DEFAULT_ALARM_SOURCE_MODE,
                ): SelectSelector(
                    SelectSelectorConfig(
                        options=get_alarm_source_mode_options(is_de),
                        mode=SelectSelectorMode.LIST,
                    )
                ) if SelectSelector else str,
                vol.Optional(
                    CONF_WORKDAY_ENTITY,
                    description={"suggested_value": self._options.get(CONF_WORKDAY_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="binary_sensor")
                ) if EntitySelector else str,
                vol.Required(
                    CONF_WORKDAY_ONLY,
                    default=_opt_bool(self._options, CONF_WORKDAY_ONLY, DEFAULT_WORKDAY_ONLY),
                ): bool,
                vol.Optional(
                    CONF_CALENDAR_ENTITY,
                    description={"suggested_value": self._options.get(CONF_CALENDAR_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="calendar")
                ) if EntitySelector else str,
                vol.Required(
                    CONF_CALENDAR_BEHAVIOR,
                    default=self._options.get(CONF_CALENDAR_BEHAVIOR)
                    or CALENDAR_BEHAVIOR_NONE,
                ): SelectSelector(
                    SelectSelectorConfig(
                        options=get_calendar_behavior_options(is_de),
                        mode=SelectSelectorMode.DROPDOWN,
                    )
                ) if SelectSelector else str,
            }
        )
        return self.async_show_form(step_id="schedule", data_schema=schema)

    # 2. Presence & Dynamic Sensors (Winter-Offset, Rain, Sleep-Tracker)
    async def async_step_conditions(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure presence gating and weather/sleep dynamic shift."""
        self._init_options()
        if user_input is not None:
            self._options.update(user_input)
            return self.async_create_entry(title="", data=self._options)

        schema = vol.Schema(
            {
                vol.Optional(
                    CONF_PERSON_ENTITIES,
                    description={"suggested_value": self._options.get(CONF_PERSON_ENTITIES) or []},
                ): EntitySelector(
                    EntitySelectorConfig(domain="person", multiple=True)
                ) if EntitySelector else list,
                vol.Required(
                    CONF_PERSON_HOME_REQUIRED,
                    default=_opt_bool(
                        self._options, CONF_PERSON_HOME_REQUIRED, DEFAULT_PERSON_HOME_REQUIRED
                    ),
                ): bool,
                vol.Optional(
                    CONF_WEATHER_TEMP_ENTITY,
                    description={"suggested_value": self._options.get(CONF_WEATHER_TEMP_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="sensor")
                ) if EntitySelector else str,
                vol.Required(
                    CONF_WEATHER_TEMP_THRESHOLD,
                    default=_opt_float(
                        self._options, CONF_WEATHER_TEMP_THRESHOLD, DEFAULT_WEATHER_TEMP_THRESHOLD
                    ),
                ): vol.Coerce(float),
                vol.Required(
                    CONF_WEATHER_TEMP_OFFSET,
                    default=_opt_int(
                        self._options, CONF_WEATHER_TEMP_OFFSET, DEFAULT_WEATHER_TEMP_OFFSET
                    ),
                ): vol.Coerce(int),
                vol.Optional(
                    CONF_WEATHER_RAIN_ENTITY,
                    description={"suggested_value": self._options.get(CONF_WEATHER_RAIN_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain=["binary_sensor", "sensor"])
                ) if EntitySelector else str,
                vol.Required(
                    CONF_WEATHER_RAIN_OFFSET,
                    default=_opt_int(
                        self._options, CONF_WEATHER_RAIN_OFFSET, DEFAULT_WEATHER_RAIN_OFFSET
                    ),
                ): vol.Coerce(int),
                vol.Optional(
                    CONF_SLEEP_STAGE_ENTITY,
                    description={"suggested_value": self._options.get(CONF_SLEEP_STAGE_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="sensor")
                ) if EntitySelector else str,
                vol.Required(
                    CONF_SLEEP_STAGE_WINDOW,
                    default=_opt_int(
                        self._options, CONF_SLEEP_STAGE_WINDOW, DEFAULT_SLEEP_STAGE_WINDOW
                    ),
                ): vol.Coerce(int),
            }
        )
        return self.async_show_form(step_id="conditions", data_schema=schema)

    # 3. Phase 1: Pre-Alarm
    async def async_step_phase1_pre_alarm(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure Phase 1: Pre-Alarm soft wake actions."""
        self._init_options()
        if user_input is not None:
            self._options.update(user_input)
            return self.async_create_entry(title="", data=self._options)

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_PRE_ALARM_ENABLED,
                    default=_opt_bool(
                        self._options, CONF_PRE_ALARM_ENABLED, DEFAULT_PRE_ALARM_ENABLED
                    ),
                ): bool,
                vol.Required(
                    CONF_PRE_ALARM_DURATION,
                    default=_opt_int(
                        self._options, CONF_PRE_ALARM_DURATION, DEFAULT_PRE_ALARM_DURATION
                    ),
                ): vol.Coerce(int),
                vol.Optional(
                    CONF_PRE_ALARM_LIGHT_ENTITIES,
                    description={"suggested_value": self._options.get(CONF_PRE_ALARM_LIGHT_ENTITIES) or []},
                ): EntitySelector(
                    EntitySelectorConfig(domain="light", multiple=True)
                ) if EntitySelector else list,
                vol.Required(
                    CONF_PRE_ALARM_LIGHT_START_BRIGHTNESS,
                    default=_opt_int(
                        self._options,
                        CONF_PRE_ALARM_LIGHT_START_BRIGHTNESS,
                        DEFAULT_PRE_ALARM_LIGHT_START_BRIGHTNESS,
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=1, max=100)),
                vol.Required(
                    CONF_PRE_ALARM_LIGHT_END_BRIGHTNESS,
                    default=_opt_int(
                        self._options,
                        CONF_PRE_ALARM_LIGHT_END_BRIGHTNESS,
                        DEFAULT_PRE_ALARM_LIGHT_END_BRIGHTNESS,
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=1, max=100)),
                vol.Optional(
                    CONF_PRE_ALARM_COVER_ENTITIES,
                    description={"suggested_value": self._options.get(CONF_PRE_ALARM_COVER_ENTITIES) or []},
                ): EntitySelector(
                    EntitySelectorConfig(domain="cover", multiple=True)
                ) if EntitySelector else list,
                vol.Required(
                    CONF_PRE_ALARM_COVER_POSITION,
                    default=_opt_int(
                        self._options,
                        CONF_PRE_ALARM_COVER_POSITION,
                        DEFAULT_PRE_ALARM_COVER_POSITION,
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=0, max=100)),
                vol.Optional(
                    CONF_PRE_ALARM_SCRIPT_ENTITY,
                    description={"suggested_value": self._options.get(CONF_PRE_ALARM_SCRIPT_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="script")
                ) if EntitySelector else str,
            }
        )
        return self.async_show_form(step_id="phase1_pre_alarm", data_schema=schema)

    # 4. Phase 2: Main Alarm
    async def async_step_phase2_main_alarm(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure Phase 2: Main Alarm audio, TTS and script actions."""
        self._init_options()
        if user_input is not None:
            self._options.update(user_input)
            return self.async_create_entry(title="", data=self._options)

        is_de = is_de_lang(self.hass)
        default_tts = DEFAULT_MAIN_TTS_MESSAGE_DE if is_de else DEFAULT_MAIN_TTS_MESSAGE_EN

        schema = vol.Schema(
            {
                vol.Optional(
                    CONF_MAIN_MEDIA_PLAYER_ENTITIES,
                    description={"suggested_value": self._options.get(CONF_MAIN_MEDIA_PLAYER_ENTITIES) or []},
                ): EntitySelector(
                    EntitySelectorConfig(domain="media_player", multiple=True)
                ) if EntitySelector else list,
                vol.Optional(
                    CONF_MAIN_AUDIO_CONTENT_ID,
                    description={"suggested_value": self._options.get(CONF_MAIN_AUDIO_CONTENT_ID) or ""},
                ): str,
                vol.Required(
                    CONF_MAIN_AUDIO_FADE_IN,
                    default=_opt_bool(
                        self._options, CONF_MAIN_AUDIO_FADE_IN, DEFAULT_MAIN_AUDIO_FADE_IN
                    ),
                ): bool,
                vol.Required(
                    CONF_MAIN_AUDIO_FADE_DURATION,
                    default=_opt_int(
                        self._options,
                        CONF_MAIN_AUDIO_FADE_DURATION,
                        DEFAULT_MAIN_AUDIO_FADE_DURATION,
                    ),
                ): vol.Coerce(int),
                vol.Required(
                    CONF_MAIN_AUDIO_TARGET_VOLUME,
                    default=_opt_float(
                        self._options,
                        CONF_MAIN_AUDIO_TARGET_VOLUME,
                        DEFAULT_MAIN_AUDIO_TARGET_VOLUME,
                    ),
                ): vol.All(vol.Coerce(float), vol.Range(min=0.05, max=1.0)),
                vol.Required(
                    CONF_MAIN_TTS_ENABLED,
                    default=_opt_bool(
                        self._options, CONF_MAIN_TTS_ENABLED, DEFAULT_MAIN_TTS_ENABLED
                    ),
                ): bool,
                vol.Optional(
                    CONF_MAIN_TTS_MEDIA_PLAYER,
                    description={"suggested_value": self._options.get(CONF_MAIN_TTS_MEDIA_PLAYER)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="media_player")
                ) if EntitySelector else str,
                vol.Required(
                    CONF_MAIN_TTS_VOLUME,
                    default=_opt_float(
                        self._options, CONF_MAIN_TTS_VOLUME, DEFAULT_MAIN_TTS_VOLUME
                    ),
                ): vol.All(vol.Coerce(float), vol.Range(min=0.05, max=1.0)),
                vol.Required(
                    CONF_MAIN_TTS_DELAY,
                    default=_opt_int(
                        self._options, CONF_MAIN_TTS_DELAY, DEFAULT_MAIN_TTS_DELAY
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=0, max=300)),
                vol.Required(
                    CONF_MAIN_TTS_MESSAGE,
                    default=self._options.get(CONF_MAIN_TTS_MESSAGE) or default_tts,
                ): str,
                vol.Optional(
                    CONF_MAIN_SCRIPT_ENTITY,
                    description={"suggested_value": self._options.get(CONF_MAIN_SCRIPT_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="script")
                ) if EntitySelector else str,
            }
        )
        return self.async_show_form(step_id="phase2_main_alarm", data_schema=schema)

    # 5. Phase 3: Escalation
    async def async_step_phase3_escalation(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure Phase 3: Escalation mode anti-oversleep."""
        self._init_options()
        if user_input is not None:
            self._options.update(user_input)
            return self.async_create_entry(title="", data=self._options)

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_ESCALATION_ENABLED,
                    default=_opt_bool(
                        self._options, CONF_ESCALATION_ENABLED, DEFAULT_ESCALATION_ENABLED
                    ),
                ): bool,
                vol.Required(
                    CONF_ESCALATION_DELAY,
                    default=_opt_int(
                        self._options, CONF_ESCALATION_DELAY, DEFAULT_ESCALATION_DELAY
                    ),
                ): vol.Coerce(int),
                vol.Required(
                    CONF_ESCALATION_VOLUME,
                    default=_opt_float(
                        self._options, CONF_ESCALATION_VOLUME, DEFAULT_ESCALATION_VOLUME
                    ),
                ): vol.All(vol.Coerce(float), vol.Range(min=0.1, max=1.0)),
                vol.Required(
                    CONF_ESCALATION_VOLUME_FADE_DURATION,
                    default=_opt_int(
                        self._options,
                        CONF_ESCALATION_VOLUME_FADE_DURATION,
                        DEFAULT_ESCALATION_VOLUME_FADE_DURATION,
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=0, max=120)),
                vol.Optional(
                    CONF_ESCALATION_LIGHT_ENTITIES,
                    description={"suggested_value": self._options.get(CONF_ESCALATION_LIGHT_ENTITIES) or []},
                ): EntitySelector(
                    EntitySelectorConfig(domain="light", multiple=True)
                ) if EntitySelector else list,
                vol.Required(
                    CONF_ESCALATION_LIGHT_BRIGHTNESS,
                    default=_opt_int(
                        self._options,
                        CONF_ESCALATION_LIGHT_BRIGHTNESS,
                        DEFAULT_ESCALATION_LIGHT_BRIGHTNESS,
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=10, max=100)),
                vol.Optional(
                    CONF_ESCALATION_COVER_ENTITIES,
                    description={"suggested_value": self._options.get(CONF_ESCALATION_COVER_ENTITIES) or []},
                ): EntitySelector(
                    EntitySelectorConfig(domain="cover", multiple=True)
                ) if EntitySelector else list,
                vol.Required(
                    CONF_ESCALATION_COVER_POSITION,
                    default=_opt_int(
                        self._options,
                        CONF_ESCALATION_COVER_POSITION,
                        DEFAULT_ESCALATION_COVER_POSITION,
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=0, max=100)),
                vol.Optional(
                    CONF_ESCALATION_SCRIPT_ENTITY,
                    description={"suggested_value": self._options.get(CONF_ESCALATION_SCRIPT_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="script")
                ) if EntitySelector else str,
            }
        )
        return self.async_show_form(step_id="phase3_escalation", data_schema=schema)

    # 6. Snooze & Dismiss Anti-Cheat
    async def async_step_snooze_dismiss(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure snooze duration, max snooze limit and anti-cheat dismiss triggers."""
        self._init_options()
        if user_input is not None:
            self._options.update(user_input)
            return self.async_create_entry(title="", data=self._options)

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_SNOOZE_DURATION,
                    default=_opt_int(
                        self._options, CONF_SNOOZE_DURATION, DEFAULT_SNOOZE_DURATION
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=1, max=60)),
                vol.Required(
                    CONF_MAX_SNOOZE_COUNT,
                    default=_opt_int(
                        self._options, CONF_MAX_SNOOZE_COUNT, DEFAULT_MAX_SNOOZE_COUNT
                    ),
                ): vol.All(vol.Coerce(int), vol.Range(min=0, max=10)),
                vol.Optional(
                    CONF_SNOOZE_BUTTON_ENTITY,
                    description={"suggested_value": self._options.get(CONF_SNOOZE_BUTTON_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain=["event", "sensor", "binary_sensor"])
                ) if EntitySelector else str,
                vol.Optional(
                    CONF_SNOOZE_BUTTON_EVENT,
                    description={"suggested_value": self._options.get(CONF_SNOOZE_BUTTON_EVENT) or ""},
                ): str,
                vol.Optional(
                    CONF_DISMISS_BUTTON_ENTITY,
                    description={"suggested_value": self._options.get(CONF_DISMISS_BUTTON_ENTITY)},
                ): EntitySelector(
                    EntitySelectorConfig(domain=["event", "sensor", "binary_sensor"])
                ) if EntitySelector else str,
                vol.Optional(
                    CONF_DISMISS_BUTTON_EVENT,
                    description={"suggested_value": self._options.get(CONF_DISMISS_BUTTON_EVENT) or ""},
                ): str,
                vol.Optional(
                    CONF_DISMISS_MOTION_ENTITIES,
                    description={"suggested_value": self._options.get(CONF_DISMISS_MOTION_ENTITIES) or []},
                ): EntitySelector(
                    EntitySelectorConfig(domain="binary_sensor", multiple=True)
                ) if EntitySelector else list,
                vol.Optional(
                    CONF_DISMISS_POWER_SENSOR,
                    description={"suggested_value": self._options.get(CONF_DISMISS_POWER_SENSOR)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="sensor")
                ) if EntitySelector else str,
                vol.Required(
                    CONF_DISMISS_POWER_THRESHOLD,
                    default=_opt_float(
                        self._options,
                        CONF_DISMISS_POWER_THRESHOLD,
                        DEFAULT_DISMISS_POWER_THRESHOLD,
                    ),
                ): vol.Coerce(float),
                vol.Optional(
                    CONF_DISMISS_INPUT_BOOLEAN,
                    description={"suggested_value": self._options.get(CONF_DISMISS_INPUT_BOOLEAN)},
                ): EntitySelector(
                    EntitySelectorConfig(domain="input_boolean")
                ) if EntitySelector else str,
            }
        )
        return self.async_show_form(step_id="snooze_dismiss", data_schema=schema)
