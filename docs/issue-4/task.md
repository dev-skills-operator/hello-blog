# Issue #4 任务拆解

| # | 任务 | 产出 | 提交 |
|---|------|------|------|
| 1 | 更新/追加验收测试（红） | `tests/test_posts.py`（4 条目 + 北京断言） | `test(#4)` |
| 2 | 实现北京文章 `id=4`（绿） | `app.py` `POSTS` 追加 5 小节段落 | `feat(#4)` |
| 3 | `preview.html` 同步北京标题 | `preview.html` 追加条目 | `feat(#4)` |
| 4 | 全量测试 + 字数实测 | `python3 -m unittest discover -s tests -p "test_*.py"` 全绿、≥800 字 | — |
| 5 | 自审查 + 敏感增量扫描 + 在途 PR 扫描 | 通过后建 PR（base=main，叠栈 PR #5） | — |
| 6 | Issue 评论 + A2A QA + tasks complete | 收尾 | — |

测试 seam：Flask test_client 路由 + `POSTS` 结构（复用 Issue #3 seam）。
