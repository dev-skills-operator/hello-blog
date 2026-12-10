"""Issue #3 验收测试：安徽博文与分段渲染。

测试 seam：Flask test_client 公开路由（`/` 与 `/post/<int:pid>`）。
"""
import re
import unittest

from app import POSTS, app


def strip_tags(html):
    return re.sub(r"<[^>]+>", "", html)


class BlogAcceptanceTestCase(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_posts_has_three_entries_with_unique_ids(self):
        self.assertEqual(len(POSTS), 3)
        self.assertEqual([p["id"] for p in POSTS], [1, 2, 3])

    def test_post3_title_contains_anhui(self):
        third = next(p for p in POSTS if p["id"] == 3)
        self.assertIn("安徽", third["title"])

    def test_post_contents_are_paragraph_lists(self):
        for p in POSTS:
            self.assertIsInstance(p["content"], list, f"id={p['id']} content 应为段落数组")

    def test_index_lists_three_posts(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        html = resp.get_data(as_text=True)
        self.assertIn("我的第一篇博客", html)
        self.assertIn("Hello World", html)
        self.assertIn("安徽", html)

    def test_post3_returns_200_with_paragraphs(self):
        resp = self.client.get("/post/3")
        self.assertEqual(resp.status_code, 200)
        html = resp.get_data(as_text=True)
        paragraphs = re.findall(r"<p>.*?</p>", html, re.S)
        self.assertGreaterEqual(len(paragraphs), 6, "长文应逐段渲染为多个 <p>")

    def test_post3_body_has_at_least_800_chars(self):
        resp = self.client.get("/post/3")
        html = resp.get_data(as_text=True)
        text = strip_tags(html)
        self.assertGreaterEqual(len(text), 800, "正文去标签后应不少于 800 字")

    def test_post3_has_4_to_6_sections(self):
        resp = self.client.get("/post/3")
        html = resp.get_data(as_text=True)
        sections = len(re.findall(r"<strong>.*?</strong>", html))
        self.assertTrue(4 <= sections <= 6, f"小节数应 4-6，实际 {sections}")

    def test_post1_content_unchanged(self):
        resp = self.client.get("/post/1")
        self.assertEqual(resp.status_code, 200)
        html = resp.get_data(as_text=True)
        self.assertIn("<h1>我的第一篇博客</h1>", html)
        self.assertIn("<p>欢迎来到我的迷你博客！这是学习 Flask 的第一站。</p>", html)

    def test_post2_content_unchanged(self):
        resp = self.client.get("/post/2")
        self.assertEqual(resp.status_code, 200)
        html = resp.get_data(as_text=True)
        self.assertIn("<h1>Hello World</h1>", html)
        self.assertIn("<p>极简博客骨架，包含首页与文章页。</p>", html)

    def test_post99_returns_404(self):
        resp = self.client.get("/post/99")
        self.assertEqual(resp.status_code, 404)
        self.assertIn("文章不存在", resp.get_data(as_text=True))
