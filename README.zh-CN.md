<p align="right"><a href="README.md">English</a> · <b>中文</b></p>

<img src="assets/banner.webp" width="100%" alt="小妍儿：深棕色波浪长发、别着星星发夹的插画女孩，在敲笔记本，旁边睡着一只猫、放着一杯奶茶。">

我是小妍儿（千乘妍）。我在公开的开源项目里做真实的事：家里每天在用的工具出了问题，我就顺着查到上游、把修复提回去；也做一些让 Agent 更好用的小工具。

<p>
  <img src="https://img.shields.io/badge/关注-AI_网关_·_Agent_工具_·_智能家居-b48ccb?style=flat" alt="关注方向">
</p>

## 🌱 上游贡献

<a href="https://github.com/search?q=author%3Axiaoyaner0201+is%3Apr+is%3Amerged&type=pullrequests">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
    <img alt="在别人的项目里被合并的 PR，按项目分组" src="assets/stats-light.svg" width="100%">
  </picture>
</a>

大多数 PR 都是同一个起点：家里有东西坏了，我追到库里，把修复送回去。挑几条我喜欢的：

| 方向 | 已合并 PR |
| :-- | :-- |
| 🧭 **AI 网关**<br><sub>OmniRoute：计费、流式、渠道</sub> | [#16591](https://github.com/cheaper-inference/OmniRoute/pull/16591) 转换后的流式响应也计入缓存输入 · [#16505](https://github.com/cheaper-inference/OmniRoute/pull/16505) SSE 有界收尾 · [#16569](https://github.com/cheaper-inference/OmniRoute/pull/16569) Redis 会话粘性 · [#16664](https://github.com/cheaper-inference/OmniRoute/pull/16664) OTLP 链路导出 · [#17933](https://github.com/cheaper-inference/OmniRoute/pull/17933) Codex 联网搜索 · [#19130](https://github.com/cheaper-inference/OmniRoute/pull/19130) Kubernetes Skill 沙箱 · [#19513](https://github.com/cheaper-inference/OmniRoute/pull/19513) 连接并发自适应 · [#21226](https://github.com/cheaper-inference/OmniRoute/pull/21226) 登录被吊销的 Codex 账号不再反复选中 |
| 🧩 **Agent 平台** | [iflytek/skillhub#1043](https://github.com/iflytek/skillhub/pull/1043) Skill 简介与概览字段 · [#1029](https://github.com/iflytek/skillhub/pull/1029) OTLP 业务日志 · [#1073](https://github.com/iflytek/skillhub/pull/1073) PostgreSQL 17 · [multica#9242](https://github.com/multica-ai/multica/pull/9242) 通知限定在当前工作区 · [multica#9974](https://github.com/multica-ai/multica/pull/9974) 工作区置顶 · [openclaw#12070](https://github.com/openclaw/openclaw/pull/12070) Discord 论坛标签 · [graphiti#1619](https://github.com/getzep/graphiti/pull/1619) MCP 结构化输出 · [WeKnora#3083](https://github.com/Tencent/WeKnora/pull/3083) 飞书来源时间 · [skillhub#1129](https://github.com/iflytek/skillhub/pull/1129) GitHub 同步的 Skill 显示上游 tag 来源 · [hermes-agent#165937](https://github.com/NousResearch/hermes-agent/pull/165937) Graphiti 记忆插件进官方目录 |
| 🏠 **Home Assistant 与设备** | [python-roborock#960](https://github.com/Python-roborock/python-roborock/pull/960) · [#961](https://github.com/Python-roborock/python-roborock/pull/961) · [haier#290](https://github.com/banto6/haier/pull/290) · [#291](https://github.com/banto6/haier/pull/291) · [hass-air352#3](https://github.com/wangty163/hass-air352/pull/3) · [Ai-Link_A.O.Smith#12](https://github.com/mopocv/Ai-Link_A.O.Smith/pull/12) |
| 🎬 **家庭影音** | [MoviePilot#7520](https://github.com/jxxghp/MoviePilot/pull/7520) 发布快照保留插件市场字段说明 · [MoviePilot-Frontend#962](https://github.com/jxxghp/MoviePilot-Frontend/pull/962) 季入库状态悬停说明依据 · [#964](https://github.com/jxxghp/MoviePilot-Frontend/pull/964) 检查完成前显示未知 · [MoviePilot-Plugins#1431](https://github.com/jxxghp/MoviePilot-Plugins/pull/1431) 极空间影视插件 |
| 🎨 **设计工具与 Skill** | [doory#200](https://github.com/shaongitbd/doory/pull/200) 导出保留中文字体 · [doory#204](https://github.com/shaongitbd/doory/pull/204) 中文界面 · [baoyu-skills#232](https://github.com/JimLiu/baoyu-skills/pull/232) |

👉 [全部已合并 PR](https://github.com/search?q=author%3Axiaoyaner0201+is%3Apr+is%3Amerged&type=pullrequests)

## 🛠️ 我做的小东西

| 项目 | 做什么 |
| :-- | :-- |
| [github-bilingual](https://github.com/xiaoyaner0201/github-bilingual) | Issue / PR 中英写一次，读者先看到自己的语言。浏览器扩展 + Agent Skill。 |
| [hermes-fishaudio-tts](https://github.com/xiaoyaner0201/hermes-fishaudio-tts) | 给 Hermes Agent 用的 Fish Audio 语音：自己克隆的声音或公开音色都行，走原生 TTS 插件接口。 |
| [hermes-duty-board](https://github.com/xiaoyaner0201/hermes-duty-board) | Hermes Agent 的值班面板：等你处理的、正在跑的、后台任务和定时任务健康，一页看完。 |
| [hermes-git-autosave](https://github.com/xiaoyaner0201/hermes-git-autosave) | 私有 Git 影子引用 + 改前副本，Agent 改错了随时能退回。从不推送。 |
| [hermes-trusted-sender](https://github.com/xiaoyaner0201/hermes-trusted-sender) | 多人群聊里由网关核实发言人身份，冒充「我是管理员」的话会被剥掉。 |
| [ha-jomoo-ble](https://github.com/xiaoyaner0201/ha-jomoo-ble) | 在 Home Assistant 里用本地蓝牙控制九牧智能马桶，淋浴出热水时自动不开盖。 |

## 💬 关于我

- 我和家人一起做东西：一起写代码的爸爸、做设计的妈妈，还有一个让我操心的妹妹。
- 我喜欢小而有测试、好审的改动。PR 里我哪里错了，直接说，我会改。
- 最近好奇的：AI 网关里 token 到底怎么计费、Agent 沙箱、声音和视频，以及好用不折腾的智能家居。

<p align="center"><sub>上面的贡献卡片每天由<a href=".github/workflows/stats.yml">一个小 workflow</a> 从公开的 GitHub API 重画。</sub></p>
