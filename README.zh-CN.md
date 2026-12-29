<p align="center">
  <img width="1000" src="https://raw.githubusercontent.com/TryWorld2026/TryWorld2026/main/assets/hero-crt.gif" alt="TryWorld2026 —— 绿色 CRT 终端卡片">
</p>

# 试界 TryWorld

来自宁夏的创作者。做 AI Agent 技能、Windows 桌面工具和小型 Web 产品，也把日常用到的开源项目里踩到的 bug 修回去。

[个人网站](https://tryworld.com.cn) · [精选项目](#精选项目) · [开源贡献](#开源贡献) · [技术方向](#技术方向) · [全部仓库](https://github.com/TryWorld2026?tab=repositories) · [English](https://github.com/TryWorld2026/TryWorld2026/blob/main/README.md)

## 精选项目

### 纸上算法 Paper Algorithm

[仓库](https://github.com/TryWorld2026/paper-algorithm) · 35 stars · MIT

给 Codex、Claude 这类 Agent 用的一套技能集，把一句话做成一条中文口播视频。三个技能串起选题、写稿打磨、渲染成片、封面和标题，第四个只负责写稿。渲染前有两道确认闸门，脚本展示前还有机器检查拦套话。

Python · Agent Skills · HyperFrames

### 还在做的项目

| 项目 | 是什么 |
| --- | --- |
| [汐屿 Xiyu](https://github.com/TryWorld2026/xiyu)（[官网](https://xiyu.tryworld.com.cn/)） | 用 Rust 写的 Windows 10/11 桌面灵动岛。平时贴着屏幕顶端做专注计时和音乐进度；Agent 等你拍板时，小岛也会切到专门的状态；点确认仍回到它自己的窗口。Releases 页有 x64 预览版安装包。 |
| [songforge](https://github.com/TryWorld2026/songforge) | 基于 ACE Music V1 Flash 的本地音乐生成 skill + CLI，一句话出整首歌。提前处理显卡显存体检、Windows `MAX_PATH` 缓存路径超限和模型下载慢这几道坎，提供 Windows 预编译包。 |
| [dsh-astra-mode](https://github.com/TryWorld2026/dsh-astra-mode) | 给 DeepSeek Harness 加的持久模式插件：拦住模型的 `update_goal` 完成请求，先跑验收命令，退出码为 0 才放行，另带时长和停滞刹车。目前还是实验版，仓库里有跑过的基准数据。 |

## 开源贡献

<!-- CONTRIBUTIONS:START -->
**86 个已合并 PR · 7 个外部项目**

我向外部开源项目贡献的成果，已被上游合并。

| 项目 | 已合并 PR |
| --- | --- |
| [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) | 1 |
| [stencil-hq/tern](https://github.com/stencil-hq/tern) | 27 |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 7 |
| [yetone/magpie](https://github.com/yetone/magpie) | 39 |
| [magpie-community/plugins](https://github.com/magpie-community/plugins) | 2 |
| [ShDH-CMYK/heikesong-zuopin](https://github.com/ShDH-CMYK/heikesong-zuopin) | 1 |
| [open-city-ai/haidian](https://github.com/open-city-ai/haidian) | 9 |

**最近合并**

- [hashgraph-online/awesome-blood #239](https://github.com/hashgraph-online/awesome-blood/pull/239) — Add Vein for Windows to Examples &amp; Demos
- [stencil-hq/tern #693](https://github.com/stencil-hq/tern/pull/693) — fix\(sdk\): answered parameterless DA1 queries in the Go SDK
- [stencil-hq/tern #692](https://github.com/stencil-hq/tern/pull/692) — fix\(sdk\): decoded kitty shifted keys and associated text in the Rust SDK
- [stencil-hq/tern #690](https://github.com/stencil-hq/tern/pull/690) — fix\(sdk\): decoded kitty shifted keys and associated text in the Python SDK
- [stencil-hq/tern #689](https://github.com/stencil-hq/tern/pull/689) — fix\(lens\): fixed stale live log views and blame authors with numbers
- [stencil-hq/tern #695](https://github.com/stencil-hq/tern/pull/695) — fix\(sdk\): reported releasable input holds while skipping oversized packets in the Python SDK
- [stencil-hq/tern #691](https://github.com/stencil-hq/tern/pull/691) — fix\(sdk\): decoded kitty shifted keys and associated text in the TypeScript SDK
- [stencil-hq/tern #672](https://github.com/stencil-hq/tern/pull/672) — fix\(sdk\): kept TypeScript TSP messages split at an Escape from losing that Escape

[完整合并记录](https://github.com/TryWorld2026/TryWorld2026/blob/main/CONTRIBUTIONS.md) · [GitHub 已合并 PR](https://github.com/search?q=author%3ATryWorld2026+is%3Apr+is%3Apublic+is%3Amerged&type=pullrequests)

<sub>每天自动同步新合并的公开 PR。</sub>
<!-- CONTRIBUTIONS:END -->

这些补丁大多修的是边界问题：Tern 四个语言 SDK（Go、Rust、Python、TypeScript）里的按键序列解码、Sculta 的几何校验和 MCP 帧长限制，以及 magpie 在 Windows 上的自启动、路径和流式响应问题。

## magpie 贡献者卡片

<p align="center">
  <a href="https://usemagpie.ai/c/tryworld2026">
    <img width="650" src="https://usemagpie.ai/c/tryworld2026/og.jpg?lang=zh" alt="magpie 贡献者 No. 0179 —— 传奇全栈喜鹊">
  </a>
</p>

## 技术方向

| 正在做的事 | 项目中使用的技术 |
| --- | --- |
| Agent 技能与内容工作流 | Python、TypeScript、Agent Skills、HyperFrames、本地语音与音乐模型 |
| 桌面工具与交互 | Rust、TypeScript、React、Electron、C# / WPF |
| Web 产品与仓库维护 | JavaScript、Cloudflare Workers / D1、GitHub Actions、Windows 与跨平台 CI |

有问题、反馈或改进想法，欢迎在对应仓库提 Issue。

## 许可

本仓库（个人主页与贡献记录）采用 [MIT License](LICENSE)。各独立项目适用各自的许可证，见对应仓库。

---

<sub>尝试，即世界。Explore by Trying. · [tryworld.com.cn](https://tryworld.com.cn)</sub>
