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
**68 merged PRs · 6 external projects**

My contributions accepted and merged into external open-source projects.

| Project | Merged PRs |
| --- | --- |
| [stencil-hq/tern](https://github.com/stencil-hq/tern) | 10 |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 7 |
| [yetone/magpie](https://github.com/yetone/magpie) | 39 |
| [magpie-community/plugins](https://github.com/magpie-community/plugins) | 2 |
| [ShDH-CMYK/heikesong-zuopin](https://github.com/ShDH-CMYK/heikesong-zuopin) | 1 |
| [open-city-ai/haidian](https://github.com/open-city-ai/haidian) | 9 |

**Recently merged**

- [stencil-hq/tern #467](https://github.com/stencil-hq/tern/pull/467) — fix\(sdk\): dropped malformed UTF-8 bytes in TypeScript key decoding
- [stencil-hq/tern #465](https://github.com/stencil-hq/tern/pull/465) — fix\(sdk\): decoded modifyOtherKeys, Alt+Escape and cursor reports in Rust keys
- [stencil-hq/tern #464](https://github.com/stencil-hq/tern/pull/464) — fix\(sdk\): decoded modifyOtherKeys, Alt+Escape and cursor reports in Python keys
- [stencil-hq/tern #457](https://github.com/stencil-hq/tern/pull/457) — fix\(sdk\): kept an Escape before an OSC 5522 packet from merging into the next key
- [stencil-hq/tern #447](https://github.com/stencil-hq/tern/pull/447) — fix\(ui\): ran new\_tab overrides from session tab controls
- [stencil-hq/tern #434](https://github.com/stencil-hq/tern/pull/434) — fix\(i18n\): completed missing Traditional Chinese translations
- [stencil-hq/tern #431](https://github.com/stencil-hq/tern/pull/431) — fix\(sdk\): passed OSC 5522 clipboard packets to Go programs
- [stencil-hq/tern #429](https://github.com/stencil-hq/tern/pull/429) — fix\(sdk\): passed OSC 5522 clipboard packets to TypeScript programs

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
