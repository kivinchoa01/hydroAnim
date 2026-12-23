# 液压传动 Flash 动画网页版

使用开源 Flash 模拟器 [Ruffle](https://ruffle.rs/) 在浏览器中播放课程用的 `.swf` 动画，无需 Flash 插件或本地程序。

在线地址：<https://kivinchoa01.github.io/hydroAnim/>

## 目录结构

- `index.html` — 播放器页面
- `list.json` — 动画清单（由 `更新列表.bat` 自动生成）
- `animations/` — 全部 `.swf` 文件，按来源分目录
- `update_list.py` / `更新列表.bat` — 重新扫描 `animations/` 并生成 `list.json`
- `ruffle/` — Ruffle Web 运行时（`ruffle.js` + `.wasm`，MIT / Apache-2.0 许可；`wasm-data.js` 为 file:// 模式内嵌的 WASM 数据）

## 新增 / 删除动画

1. 把新的 `.swf` 放进 `animations/<来源分组>/` 下（子目录名会显示为左侧分组标题，支持多级中文目录，单文件需小于 100 MB）；删除动画则直接删掉对应文件
2. 双击 **`更新列表.bat`**（或在终端执行 `python -X utf8 update_list.py`），看到 `list.json 已更新` 即可；`list.json` 不要手工编辑
3. 提交并推送到 GitHub：

   ```powershell
   git add -A
   git commit -m "Update animations"
   git push
   ```

   推送后 GitHub Pages 会自动重新部署，约 1–2 分钟后刷新页面即可看到变化（必要时 Ctrl+F5 强刷缓存）。

> 本地双击 `index.html` 的 file 模式不依赖 `list.json`，选中 `animations` 文件夹即可列出其中全部动画；但仍建议执行第 2 步保持清单一致。

## 部署到 GitHub Pages

1. 仓库为 **Public**（免费账号 GitHub Pages 的要求）。
2. `Settings` → `Pages`，Source 选 `Deploy from a branch`，Branch 选 `main`、目录选 `/ (root)`，保存。
3. 等待 1–3 分钟，访问 <https://kivinchoa01.github.io/hydroAnim/>。

也可以直接在仓库页面用 **Add file → Upload files** 上传文件，但更推荐用 git 推送。

## 手机观看

页面已适配手机浏览器（Android Chrome / iOS Safari 等）：

- 打开在线地址后，点击左上角 **☰ 列表** 选择动画，播放时侧栏会自动收起
- 动画画面按比例缩放显示在屏幕中间，**横屏观看效果更好**
- 建议在网络较好的环境下使用；iPhone 上"全屏"按钮可能受系统限制不可用，可横屏或隐藏地址栏观看
- 播放引擎（Ruffle WASM，压缩后约 5 MB）在页面打开后后台预加载，优先从 jsDelivr CDN 获取，失败时自动回退到本站 `ruffle/`；首次点击播放会显示"正在加载动画…"提示
- 部分老课件依赖鼠标悬停、右键菜单或精细点击，触屏下交互体验可能不如电脑，可用底部控制条或画面内的 Play/Stop 按钮控制播放

## 本地双击打开（file:// 模式）

直接双击 `index.html` 也能播放：页面检测到 `file://` 时会切换到本地模式，点击侧栏的 **"选择动画文件夹（animations）"**，选中本目录的 `animations` 文件夹即可按来源分组列出其中全部动画；也可以点 **"选择 SWF 文件…"** 只选部分文件。播放引擎的 WASM 已内嵌在 `ruffle/wasm-data.js` 中，因此不依赖本地 HTTP 服务。

## 说明

- 页面为纯静态文件，不需要后端；Ruffle 在浏览器 WebAssembly 沙箱中运行，安全风险低。
- 部署为 Public 后，任何人都能访问页面并下载 `animations/` 中的所有 `.swf` 文件，请确认课件内容允许公开。
- 中国大陆访问 `*.github.io` 可能较慢或不稳定。
- 删除文件后，旧文件仍会留在 git 历史中；如需彻底抹除历史记录，需要重建仓库或重写提交。
