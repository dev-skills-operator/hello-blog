# Issue #4 需求文档：新增一篇介绍北京的博文

## 目标

在 `app.py` 的 `POSTS` 中新增 1 篇介绍北京市的中文博文（原创中文正文，去标签后 ≥800 字，4–6 个小节），`id` 取当前最大 id + 1；首页 `/` 与 `/post/<新id>` 正常展示，长文分段可读；`preview.html` 同步追加该篇标题。

## 基线对齐

Issue #3 的 PR #5（分支 `feat/issue-3`，base `main`）尚未合入，其已引入 `content` 段落数组 + 逐段 `<p>` 渲染并新增 `id=3`。本任务以 `feat/issue-3` tip（faad0d8）为基线开发，新文章 `id=4`；不重复引入段落渲染、不与 `id=3` 撞号。

## 功能点

1. `app.py`：`POSTS` 追加段落数组结构的北京文章（`id=4`，5 个小节，事实准确）；`POST_TMPL` 沿用段落逐段渲染，不改模板。
2. `preview.html`：追加该篇标题条目。
3. `tests/test_posts.py`：追加验收用例（4 条目、id 序列、北京标题、`/post/4` 200、≥4 个 `<p>`、去标签 ≥800 字、小节 4–6、`/post/1`、`/post/2` 不变、`/post/99` 404、preview 同步）。

## 验收标准（摘自 Spec）

- 首页列表 +1 条、标题含「北京」；`/post/4` 200，去标签 ≥800 字、≥4 个 `<p>`、小节 4–6；
- `/post/1`、`/post/2` 内容不变；`/post/99` 404；
- `preview.html` 与首页列表一致；不新增依赖；
- 测试通过（`python3 -m unittest discover -s tests -p "test_*.py"`）；
- 事实准确，不编造年份/数据；`|safe` 仅用于静态常量。

## 测试 seam

复用 Flask `app.test_client()` 公开路由（`/`、`/post/<int:pid>`）与 `app.POSTS` 数据结构 —— 与 Issue #3 测试同一 seam，不新建。
