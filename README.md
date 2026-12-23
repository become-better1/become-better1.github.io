# Hao的技术笔记

访问：https://become-better1.github.io/

中文技术博客，记录 Hadoop、YARN、HDFS、Ceph 的源码阅读与故障恢复实践。现有 `FlowerGame/` 保留原样。

## 本地预览

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build.py
python3 -m http.server 8000
```

打开 http://localhost:8000 。站点没有在线字体、CDN 脚本或运行时构建依赖。

## 发布一篇文章

1. 在 `content/posts/` 创建同名的 Markdown 和 JSON 文件，例如 `spark-skew.md`、`spark-skew.json`。
2. JSON 填写以下元数据。文件名将作为文章 URL，发布后尽量保持不变。

```json
{
  "title": "文章标题",
  "date": "2026-12-04",
  "category": "源码与故障恢复",
  "tags": ["Spark", "性能优化"],
  "summary": "一句话介绍文章解决的问题。"
}
```

3. 正文直接从二级标题开始。支持表格、代码块和自动目录；文章内图片可放入 `assets/` 并使用 `/assets/文件名` 引用。
4. 执行 `.venv/bin/python scripts/build.py`，将源文件和生成文件一起提交、推送到 `main`。
5. GitHub Pages 从 `main` 根目录发布。到仓库 Actions 查看部署结果。

生成器会更新首页、归档、文章页、RSS 和 sitemap。`projects` 和 `about` 页面内容可在 `scripts/build.py` 调整，视觉样式在 `assets/style.css`。

## 内容说明

YARN 文章来源于作者本地技术笔记；首批迁移的 6 篇文章整理自作者 CSDN 原文，保留原始发表日期并标注校订日期与来源。博客搭建及文字整理由 AI 辅助完成。自定义补丁、实验条件与验证边界以文章说明为准。

## 迁移文章元数据

可选字段 `updated` 表示校订日期，`source_url` 和 `source_label` 表示原文链接与显示文字；`edition` 设为 `迁移校订版` 会显示迁移说明。不要将新文章的来源链接写成其他文章。首页按发布日期倒序展示最新 5 篇文章，保留精选文章，并按 category 自动生成分类、篇数和文章链接。完整列表在归档页。
