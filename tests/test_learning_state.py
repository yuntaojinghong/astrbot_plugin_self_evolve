"""自进化。通过仓库的 AstrBot 桩加载插件，拦截反思请求。"""
import asyncio
import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

root = Path(__file__).resolve().parents[1]
os.chdir(root)
stub = runpy.run_path(str(root / "tests/test_logic.py"))


class LearningTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.p = stub["new_plugin"]({"enabled": True, "auto_reflect": True,
                                     "auto_reflect_minutes": 5})
        self.p._call_reflection = AsyncMock(return_value=("", "offline"))
        self.gid = "123"

    def remember(self):
        self.p._append_history(self.gid, "user", "我喜欢看关于森林和海洋的纪录片，周末也经常去附近的公园散步。")
        self.p._last[self.gid] = {"pending": True, "reply": "之前的回复"}
        self.p.db.bump_stat(self.gid, "replies")

    async def test_04_reset(self):
        self.remember()
        await self.p._reset_text(self.gid, "确认")
        await self.p.run_reflection(self.gid)
        self.p._call_reflection.assert_not_awaited()
        self.assertNotIn(self.gid, self.p._last)
        self.assertNotIn(self.gid, self.p._history)

    async def test_reset_during_model_request(self):
        self.remember()

        async def reset_during_request(prompt):
            await self.p.reset_learning(self.gid)
            return "[]", ""

        self.p._call_reflection.side_effect = reset_during_request
        result = await self.p.run_reflection(self.gid)
        self.assertIn("丢弃", result)
        self.assertNotIn(self.gid, self.p._known_groups())

    async def test_09_pause(self):
        self.remember()
        await self.p._switch_text(self.gid, "关")
        self.assertTrue(self.p._is_paused())
        with patch("asyncio.sleep", side_effect=[None, asyncio.CancelledError()]):
            try:
                await self.p._auto_reflect_loop()
            except asyncio.CancelledError:
                pass
        self.p._call_reflection.assert_not_awaited()

    async def test_13_style_lookup(self):
        self.assertNotIn(self.gid, self.p._known_groups())
        self.p.ecosystem_style(self.gid)
        self.assertNotIn(self.gid, self.p._known_groups())


if __name__ == "__main__":
    unittest.main(verbosity=2)
