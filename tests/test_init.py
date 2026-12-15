"""Unit tests for Smart Wake __init__.py lifecycle."""
from __future__ import annotations

import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
import unittest

from tests.mock_ha import MockHomeAssistant, intent_mock

from custom_components.smart_wake import (
    _get_frontend_fs_info,
    _sync_custom_sentences,
    async_reload_entry,
    async_setup,
    async_setup_entry,
    async_unload_entry,
)
from custom_components.smart_wake.const import DOMAIN, PLATFORMS


class TestSmartWakeInit(unittest.IsolatedAsyncioTestCase):
    """Test Smart Wake setup and lifecycle."""

    async def asyncSetUp(self) -> None:
        """Set up test environment."""
        self.hass = MockHomeAssistant()

    async def test_async_setup(self) -> None:
        """Test integration root setup."""
        intent_mock.async_register.reset_mock()
        res = await async_setup(self.hass, {})
        self.assertTrue(res)
        self.assertIn(DOMAIN, self.hass.data)
        intent_mock.async_register.assert_not_called()

        executor_targets = [
            call.args[0] for call in self.hass.async_add_executor_job.call_args_list
        ]
        self.assertIn(_sync_custom_sentences, executor_targets)
        self.assertIn(_get_frontend_fs_info, executor_targets)

    async def test_async_setup_and_unload_entry(self) -> None:
        """Test setup and unload of a config entry."""
        entry = MagicMock()
        entry.entry_id = "test_entry_123"
        entry.data = {
            "name": "Wecker Schlafzimmer",
            "time": "06:30",
            "enabled": True,
            "days": ["mon", "tue", "wed", "thu", "fri"],
        }
        entry.options = {}
        entry.async_on_unload = MagicMock()
        entry.add_update_listener = MagicMock()

        # Setup entry
        res = await async_setup_entry(self.hass, entry)
        self.assertTrue(res)
        self.assertIn("test_entry_123", self.hass.data[DOMAIN])
        alarm = self.hass.data[DOMAIN]["test_entry_123"]
        self.assertEqual(alarm.name, "Wecker Schlafzimmer")
        self.assertEqual(alarm.time_str, "06:30")

        # Test reload listener
        entry.options = {"time": "07:15"}
        await async_reload_entry(self.hass, entry)
        self.assertEqual(alarm.time_str, "07:15")

        # Unload entry
        unload_res = await async_unload_entry(self.hass, entry)
        self.assertTrue(unload_res)
        self.assertNotIn("test_entry_123", self.hass.data[DOMAIN])

    async def test_sync_custom_sentences(self) -> None:
        """Test auto-synchronization of custom sentence YAMLs."""
        import os
        import shutil
        import tempfile

        langs = ("de", "en", "ru", "fr", "es", "it", "nl", "pl", "pt")
        with tempfile.TemporaryDirectory() as tmp_dir:
            self.hass.config = MagicMock()
            self.hass.config.path = MagicMock(side_effect=lambda *args: os.path.join(tmp_dir, *args))

            # 1. Initial sync creates all 9 files
            _sync_custom_sentences(self.hass)
            for lang in langs:
                lang_file = os.path.join(tmp_dir, "custom_sentences", lang, "smart_wake.yaml")
                self.assertTrue(os.path.exists(lang_file), f"Missing synced file for {lang}")

            # 2. Second sync with unchanged files skips copying
            with patch("custom_components.smart_wake.shutil.copy2", wraps=shutil.copy2) as copy_spy:
                _sync_custom_sentences(self.hass)
                copy_spy.assert_not_called()

            # 3. Modifying one destination file re-syncs only that file and restores original content
            de_file = os.path.join(tmp_dir, "custom_sentences", "de", "smart_wake.yaml")
            with open(de_file, "rb") as f:
                original_bytes = f.read()
            with open(de_file, "wb") as f:
                f.write(b"# modified\n")

            with patch("custom_components.smart_wake.shutil.copy2", wraps=shutil.copy2) as copy_spy:
                _sync_custom_sentences(self.hass)
                self.assertEqual(copy_spy.call_count, 1)
                self.assertEqual(copy_spy.call_args.args[1], de_file)

            with open(de_file, "rb") as f:
                self.assertEqual(f.read(), original_bytes)


if __name__ == "__main__":
    unittest.main()
