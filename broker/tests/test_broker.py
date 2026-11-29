#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Regression tests for capability_broker v2 (stdlib unittest, read-only)."""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import capability_broker as cb


class TestBroker(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills, cls.cands, cls.rings = cb.load()

    def test_T1_short_debug_query(self):
        r = cb.search("修 bug", None, 3, self.skills, self.rings)
        ids = [x["id"] for x in r["results"]]
        self.assertIn("systematic-debugging", ids, ids)

    def test_T2_chinese_excel(self):
        r = cb.search("excel 表格", None, 3, self.skills, self.rings)
        ids = [x["id"] for x in r["results"]]
        self.assertTrue({"xlsx", "officecli-xlsx"} & set(ids), ids)

    def test_T3_no_cross_boundary_word(self):
        r = cb.search("包覆", None, 3, self.skills, self.rings)
        ids = [x["id"] for x in r["results"]]
        self.assertNotIn("a-stock-data", ids[:1], ids)

    def test_T4_empty_query(self):
        r = cb.search("", None, 3, self.skills, self.rings)
        self.assertFalse(r["ok"])
        self.assertEqual(r["code"], "EMPTY_QUERY")

    def test_T5_overlap_installed_repo(self):
        r = cb.overlap("openai/skills", self.skills, self.cands)
        self.assertEqual(r["verdict"], "DUPLICATE")
        self.assertGreaterEqual(r["provenance_count"], 20)

    def test_T6_text_overlap(self):
        r = cb.overlap("帮我写一篇 Nature 风格的论文，需要先检索文献，再画图，最后润色并回复审稿意见",
                       self.skills, self.cands)
        self.assertEqual(r["verdict"], "OVERLAP")
        self.assertIn("R2", r.get("rings", []))

    def test_T7_candidate_duplicate(self):
        r = cb.overlap("obsidianmd/obsidian-skills", self.skills, self.cands)
        self.assertEqual(r["verdict"], "DUPLICATE")

    def test_T8_broken_skill(self):
        r = cb.overlap("ima-skills", self.skills, self.cands)
        self.assertEqual(r["verdict"], "BROKEN")

    def test_T9_plan_covers_ppt_and_order(self):
        r = cb.plan("写论文并做 PPT", self.skills, self.rings)
        ids = [s["skill"] for s in r["steps"]]
        self.assertTrue({"pptx", "officecli-pptx"} & set(ids), ids)
        self.assertIn("academic-write", ids)
        self.assertLess(ids.index("academic-write"), min(ids.index("pptx") if "pptx" in ids else 99,
                                                         ids.index("officecli-pptx") if "officecli-pptx" in ids else 99))

    def test_T10_plan_dingtalk(self):
        r = cb.plan("用钉钉发消息给张三", self.skills, self.rings)
        ids = [s["skill"] for s in r["steps"]]
        self.assertIn("dingtalk-unified", ids)

    def test_T11_limit_clamped(self):
        r = cb.search("论文", None, 999, self.skills, self.rings)
        self.assertLessEqual(len(r["results"]), 20)
        r2 = cb.search("论文", None, -1, self.skills, self.rings)
        self.assertGreaterEqual(len(r2["results"]), 1)

    def test_T12_bad_ring(self):
        r = cb.search("论文", "R99", 3, self.skills, self.rings)
        self.assertFalse(r["ok"])
        self.assertEqual(r["code"], "BAD_RING")


if __name__ == "__main__":
    unittest.main(verbosity=2)
