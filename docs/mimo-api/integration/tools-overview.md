# Overview of AI Tools

**The pay-as-you-go MiMo API and Token Plan subscription packages,**  are both supported for use in the following mainstream AI programming tools (the tool list is continuously updated), click to view the detailed access and usage guide for the corresponding tool.

## Use Tools

- **[MiMo Desktop](https://mimo.mi.com/docs/tokenplan/integration/mimo-desktop)** — The all-in-one AI desktop app for professionals—high-quality office work
- **[MiMo Code](https://mimo.mi.com/docs/tokenplan/integration/mimo-code)** — Next-Gen AI Coding Assistant
- **[OpenCode](https://mimo.mi.com/docs/tokenplan/integration/opencode)** — Open-source AI programming editor, local-first
- **[OpenClaw](https://mimo.mi.com/docs/tokenplan/integration/openclaw)** — Lightweight AI Coding CLI, Efficient Development
- **[Claude Code](https://mimo.mi.com/docs/tokenplan/integration/claudecode)** — Anthropic Official AI Programming CLI
- **[Codex](https://mimo.mi.com/docs/tokenplan/integration/codex-configuration)** — OpenAI official AI coding agent
- **[Hermes Agent](https://mimo.mi.com/docs/tokenplan/integration/hermes-agent)** — Open-source autonomous AI agent for automated tasks
- **[Kilo Code](https://mimo.mi.com/docs/tokenplan/integration/kilocode)** — VS Code Extension, Efficient Completion
- **[Chatbox AI](https://mimo.mi.com/docs/tokenplan/integration/chatbox)** — Open-source AI client for multiple models，easy to get started
- **[Cline](https://mimo.mi.com/docs/tokenplan/integration/cline)** — VS Code Plugin, Self-coded
- **[DeepSeek Harness](https://mimo.mi.com/docs/tokenplan/integration/deepseek-harness)** — DeepSeek's official AI coding agent
- **[Cherry Studio](https://mimo.mi.com/docs/tokenplan/integration/cherrystudio)** — Multi-AI Model Aggregation Client
- **[Qwen Code](https://mimo.mi.com/docs/tokenplan/integration/qwencode)** — Tongyi Qianwen AI Programming CLI
- **[CodeBuddy](https://mimo.mi.com/docs/tokenplan/integration/codebuddy)** — Tencent Cloud AI-Native IDE

## Configuration Methods for Other Tools

> Core Steps:
>
> 1. Find a compatible OpenAI protocol or Anthropic protocol, and support custom configuration Provider 
>
> 2. Replace or add as the Base URL for the corresponding protocol
>
> 3. Enter API Key, select or add MiMo model 

Supports two usage methods, but the corresponding credential acquisition methods are different:

<table>

<thead>
<tr>
<th>Usage Method</th>
<th>Description</th>
<th>Acquisition Method (BASE_URL and API Key below are examples) </th>
</tr>
</thead>
<tbody>
<tr>
<td>Pay-as-you-go MiMo API</td>
<td>Charged based on actual usage, suitable for light use</td>
<td><ul><li>BASE_URL<ul><li>OpenAI Compatibility Protocol: `https://api.xiaomimimo.com/v1`</li><li>Anthropic Compatibility Protocol: `https://api.xiaomimimo.com/anthropic`</li></ul></li><li>API Key<ul><li>Format: `sk-xxxxx`</li></ul></li></ul><br />Go to [API Keys](https://mimo.mi.com/platform/console/api-keys) to create an API Key</td>
</tr>
<tr>
<td>Token Plan</td>
<td>Fixed subscription fee, with limited calls based on the package</td>
<td><ul><li>BASE_URL<ul><li>OpenAI Compatibility Protocol: `https://token-plan-cn.xiaomimimo.com/v1`</li><li>Anthropic Compatibility Protocol: `https://token-plan-cn.xiaomimimo.com/anthropic`</li></ul></li><li>API Key<ul><li>Format (Individual): `tp-xxxxx`</li><li>Format (Team): `ttp-xxxxx`</li></ul></li></ul><br />After successful subscription, go to [Token Plan](https://mimo.mi.com/platform/console/plan-manage) to obtain the exclusive Base URL and API Key </td>
</tr>
</tbody>
</table>
