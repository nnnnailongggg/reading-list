# 我的个人阅读书单

这是现网书单的 GitHub Pages 源码，包含截至 2026-11-29 的 97 本书、9 个阅读领域和 97 张参考封面。现网来源为 [Pagey 书单](https://fox-wheat-current.pagey.site/)。

## 文件结构

| 路径 | 用途 |
| --- | --- |
| `index.html` | 生成好的静态首页，可直接打开或部署 |
| `assets/css/site.css` | 原站的布局、配色和响应式样式 |
| `assets/js/bookshelf.js` | 搜索、领域和阅读顺序筛选、分页 |
| `assets/covers/` | 97 张本地封面 |
| `data/books.json` | 书目维护源，含分类、作者、状态、评分、简介和阅读价值 |
| `tools/index.template.html` | 首页模板，含阅读路线、目录说明和页面结构 |
| `tools/build.py` | 从数据和模板重建首页 |
| `.nojekyll` | 告诉 GitHub Pages 直接发布静态文件 |

所有页面资源均使用相对路径。首页和数据已生成，部署与访问均无需安装依赖、执行构建或登录。封面版权归原权利人。

## 部署到 GitHub Pages

1. 解压 ZIP，把其中的文件和文件夹完整提交到自己的 GitHub 仓库根目录。确认 `index.html` 和 `.nojekyll` 位于仓库根目录。
2. 在仓库的 **Settings → Pages** 中选择 **Deploy from a branch**，然后选 `main` 和 `/(root)`，保存。
3. 首次上线后使用 **Settings → Pages** 中显示的网址。普通项目站通常位于 `https://你的用户名.github.io/仓库名/`。以后在同一仓库和发布分支提交变更，保持所有者、仓库名及域名配置，即可沿用同一网址。
4. 等部署完成后，用未登录窗口打开正式地址，检查实际改动和访客访问。

[GitHub 官方发布配置说明](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## 后续维护

- **书目改动**。编辑 `data/books.json`。评分、简介、阅读价值使用 `score`、`introduction`、`readingValue`。目录里的阅读状态用 `directory.status`，它也会同步到书卡。书架顺序按数组顺序，目录顺序按每项的 `directory.order`。已有书目字段可作为新增条目的示例。
- **封面和分类**。将封面放入 `assets/covers/`，在相应条目的 `cover` 中填写相对路径并更新 `coverAlt`。书目 `category` 是 `categories` 数组的零基序号。调整分类位置时同步调整书目序号。书架标签的历史缩写和样式保存在 `shelfMetaHtml`。修改优先级或作者时，检查同一条目的书卡和 `directory` 对应文字是否一致。
- **界面和内容说明**。修改 CSS、JS 或首页模板。页面默认每页 16 本。若修改每页数量，需同步修改 `assets/js/bookshelf.js` 的 `size` 与 `tools/build.py` 的 `PAGE_SIZE`，并更新模板说明。
- **重新生成**。在仓库根目录运行 `python tools/build.py`（Windows 也可用 `py tools/build.py`，需 Python 3.9 或更新版本）。把生成的 `index.html` 和修改过的源文件一起提交。
- **备份和核验**。每次更新前确保上一版已完整提交，可记录旧版提交 SHA 或打标签。更新后检查正式网址的新增内容、封面、搜索、筛选、翻页和目录页码。要回退时，可以用 Git 的 revert 提交撤销出问题的变更，并重新核验正式地址。

本地检查可在仓库目录上一级执行 `python -m http.server 8000`，再访问 `http://localhost:8000/仓库目录名/`，模拟 GitHub Pages 项目子路径。

## 导出验收

以 `/my-reading-list/` 为项目子路径，在 Chromium 的桌面宽度 1280 px 和手机宽度 375 px 下验证了封面解码、按作者搜索、组合筛选、翻页、跳页、无匹配提示、书卡详情和分类目录展开。逐条比对了现网书卡与目录，97 张封面的文件字节与现网内嵌图一致。页面实际加载仅请求自身目录内的资源。
