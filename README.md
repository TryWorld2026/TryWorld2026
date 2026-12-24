<p align="center">
  <img width="1000" src="https://raw.githubusercontent.com/TryWorld2026/TryWorld2026/main/assets/hero-crt.gif" alt="TryWorld2026 — green CRT terminal card">
</p>

# TryWorld

A maker from Ningxia, China. I build AI-agent skills, Windows desktop tools, and small web products, and I send fixes back to the open-source projects I use.

[Website](https://tryworld.com.cn) · [Featured work](#featured-work) · [Open source](#open-source) · [What I work with](#what-i-work-with) · [Repositories](https://github.com/TryWorld2026?tab=repositories) · [简体中文](https://github.com/TryWorld2026/TryWorld2026/blob/main/README.zh-CN.md)

## Featured work

### Paper Algorithm

[Repository](https://github.com/TryWorld2026/paper-algorithm) · 35 stars · MIT

An agent skill set for Codex and Claude that turns one sentence into a finished Chinese voiceover video. Three skills run the pipeline from topic selection and script polishing through rendering, covers, and titles; a fourth writes scripts only. Two confirmation gates stop the run before anything is rendered without approval, and a machine check flags stock AI phrasing in scripts.

Python · Agent Skills · HyperFrames

### Also building

| Project | What it is |
| --- | --- |
| [Xiyu](https://github.com/TryWorld2026/xiyu) ([website](https://xiyu.tryworld.com.cn/)) | A quiet Windows 10/11 desktop Dynamic Island written in Rust. Tracks focus timers and music progress, and has a dedicated state for when an AI agent waits on your decision (you still approve in the agent's own window). Preview builds for x64 are on the releases page. |
| [songforge](https://github.com/TryWorld2026/songforge) | An agent skill and CLI that runs ACE Music V1 Flash locally to turn a prompt into a full song. Handles GPU memory preflight, Windows `MAX_PATH` cache failures, and slow model downloads before they break a run. Windows prebuilt package available. |
| [dsh-astra-mode](https://github.com/TryWorld2026/dsh-astra-mode) | A persistent-mode plugin for DeepSeek Harness. Blocks `update_goal` completion until a verification command exits 0, with wall-clock and stall limits. Experimental, with benchmark results in the repo. |

## Open source

<!-- CONTRIBUTIONS:START -->
**78 merged PRs · 6 external projects**

My contributions accepted and merged into external open-source projects.

| Project | Merged PRs |
| --- | --- |
| [stencil-hq/tern](https://github.com/stencil-hq/tern) | 20 |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 7 |
| [yetone/magpie](https://github.com/yetone/magpie) | 39 |
| [magpie-community/plugins](https://github.com/magpie-community/plugins) | 2 |
| [ShDH-CMYK/heikesong-zuopin](https://github.com/ShDH-CMYK/heikesong-zuopin) | 1 |
| [open-city-ai/haidian](https://github.com/open-city-ai/haidian) | 9 |

**Recently merged**

- [stencil-hq/tern #658](https://github.com/stencil-hq/tern/pull/658) — fix\(lens\): read attached search option values as values, not flags
- [stencil-hq/tern #530](https://github.com/stencil-hq/tern/pull/530) — fix\(sdk\): decoded tmux F3 and private-use keys in Go
- [stencil-hq/tern #529](https://github.com/stencil-hq/tern/pull/529) — fix\(sdk\): decoded private-use keys, cursor reports and Alt+Escape flush in TypeScript
- [stencil-hq/tern #528](https://github.com/stencil-hq/tern/pull/528) — fix\(sdk\): decoded private-use keys and Alt+Escape flush in Rust
- [stencil-hq/tern #527](https://github.com/stencil-hq/tern/pull/527) — fix\(sdk\): decoded private-use keys and Alt+Escape flush in Python
- [stencil-hq/tern #451](https://github.com/stencil-hq/tern/pull/451) — fix\(sdk\): decoded SS3 keypad Enter in the TypeScript SDK
- [stencil-hq/tern #450](https://github.com/stencil-hq/tern/pull/450) — fix\(sdk\): decoded kitty backspace and F13-F20 keys in the Go SDK
- [stencil-hq/tern #449](https://github.com/stencil-hq/tern/pull/449) — fix\(sdk\): decoded SS3 keypad Enter in the Python SDK

[Complete merged PR archive](https://github.com/TryWorld2026/TryWorld2026/blob/main/CONTRIBUTIONS.md) · [Merged PRs on GitHub](https://github.com/search?q=author%3ATryWorld2026+is%3Apr+is%3Apublic+is%3Amerged&type=pullrequests)

<sub>Synced daily as public PRs are merged.</sub>
<!-- CONTRIBUTIONS:END -->

Most of these patches are boundary fixes: terminal key decoding across Tern's Go, Rust, Python and TypeScript SDKs, geometry validation and MCP framing in Sculta, and Windows startup, path and streaming bugs in magpie.

## magpie contributor card

<p align="center">
  <a href="https://usemagpie.ai/c/tryworld2026">
    <img width="650" src="https://usemagpie.ai/c/tryworld2026/og.jpg?lang=en" alt="magpie contributor No. 0179 — Legendary Full-Stack Magpie">
  </a>
</p>

## What I work with

| Work | Technologies used in my projects |
| --- | --- |
| Agent skills and content pipelines | Python, TypeScript, Agent Skills, HyperFrames, local TTS and music models |
| Desktop utilities and interactions | Rust, TypeScript, React, Electron, C# / WPF |
| Practical web products and maintenance | JavaScript, Cloudflare Workers / D1, GitHub Actions, Windows and cross-platform CI |

Questions, feedback or improvements? Open an issue in the relevant project.

## License

This repository (the profile page and contribution records) is under the [MIT License](LICENSE). Each standalone project carries its own license — see the corresponding repository.

---

<sub>Explore by Trying. · [tryworld.com.cn](https://tryworld.com.cn)</sub>
