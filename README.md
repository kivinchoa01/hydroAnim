# 液压传动 Flash 动画网页版

使用开源 Flash 模拟器 [Ruffle](https://ruffle.rs/) 在浏览器中播放课程用的 `.swf` 动画，无需 Flash 插件或本地程序。

## 目录结构

- `index.html` — 播放器页面
- `list.json` — 动画清单（由目录自动生成）
- `animations/` — 全部 `.swf` 原文件，按来源分目录
- `ruffle/` — Ruffle Web 运行时（`ruffle.js` + `.wasm`，MIT / Apache-2.0 许可）

## 部署到 GitHub Pages

1. 在 GitHub 新建一个仓库（例如 `hydraulic-flash-animations`）。免费账号的 GitHub Pages 要求仓库为 **Public**。
2. 在本目录打开终端执行：

   ```bash
   git init
   git add .
   git commit -m "Add hydraulic flash animations player"
   git branch -M main
   git remote add origin https://github.com/<你的用户名>/hydraulic-flash-animations.git
   git push -u origin main
   ```

3. 进入仓库 `Settings` → `Pages`，Source 选择 `Deploy from a branch`，Branch 选 `main`、目录选 `/ (root)`，保存。
4. 等待 1–3 分钟，访问 `https://<你的用户名>.github.io/hydraulic-flash-animations/`。

也可以直接在仓库页面用 **Add file → Upload files** 上传全部文件（约 100 MB，其中 `ruffle/wasm-data.js` 约 37 MB，均符合 GitHub 限制）。

## 本地双击打开（file:// 模式）

直接双击 `index.html` 也能播放：页面检测到 `file://` 时会切换到本地模式，点击侧栏的 **"选择动画文件夹（animations）"**，选中本目录的 `animations` 文件夹即可按来源分组列出其中全部动画；也可以点 **"选择 SWF 文件…"** 只选部分文件。播放引擎的 WASM 已内嵌在 `ruffle/wasm-data.js` 中，因此不依赖本地 HTTP 服务。

## 说明

- 页面为纯静态文件，不需要后端；Ruffle 在浏览器 WebAssembly 沙箱中运行，安全风险低。
- 部署为 Public 后，任何人都能访问页面并下载其中所有 `.swf` 文件，请确认课件内容允许公开。
- 中国大陆访问 `*.github.io` 可能较慢或不稳定。
- 若本机重新运行 `server.py` 那套播放器，不影响此静态版本；更新动画后需同步 `animations/` 和 `list.json`。
