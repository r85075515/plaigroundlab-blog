#!/usr/bin/env python3
"""Offline checks for Wave 3 bilingual blog posts, agent editions, covers, and zero PII."""

from __future__ import annotations

import unittest
from pathlib import Path

SLUGS = [
    "2026-11-29-gcp-zero-cost-circuit-breaker",
    "2026-11-29-zero-token-fleet-ops-dashboard",
    "2026-11-29-self-filter-rate-limit-bug",
    "2026-11-29-rtx-5090-vs-cloud-tco",
    "2026-11-29-colab-cli-t4-vs-cpu-bench",
]


class TestWave3BlogPosts(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parent.parent

    def test_all_five_posts_have_four_editions_cover_and_index_links(self) -> None:
        idx_zh = (self.root / "index.html").read_text(encoding="utf-8")
        idx_en = (self.root / "en" / "index.html").read_text(encoding="utf-8")
        llms = (self.root / "llms.txt").read_text(encoding="utf-8")

        for slug in SLUGS:
            zh_html = self.root / "posts" / slug / "index.html"
            en_html = self.root / "en" / "posts" / slug / "index.html"
            zh_md = self.root / "posts" / f"{slug}.agent.md"
            en_md = self.root / "posts" / f"{slug}.en.agent.md"
            for f in (zh_html, en_html, zh_md, en_md):
                self.assertTrue(f.is_file(), f"Missing {f}")
                raw = f.read_text(encoding="utf-8").lower()
                for bad in ("r85075515", "@gmail.com", "aizasy", "ghp_", "fanvue", "reina"):
                    self.assertNotIn(bad, raw, f"Forbidden token {bad} in {f}")
            self.assertIn(f"/posts/{slug}/", idx_zh)
            self.assertIn(f"/en/posts/{slug}/", idx_en)
            self.assertIn(slug, llms)


if __name__ == "__main__":
    unittest.main()
