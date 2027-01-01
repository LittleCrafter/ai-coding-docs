# Models

This page lists all the models currently supported by the Xiaomi MiMo API Open Platform, including model capabilities, length limits, and rate-limiting quotas, to help you select the appropriate model based on your usage scenario. 

### Rate Limiting Instructions

The platform sets a model concurrency limit for each account. When the server load is high, response delays or ` 429 ` error may occur. We recommend that you reasonably plan your request frequency and implement request retry and backoff strategies in high-concurrency scenarios to avoid triggering rate limits. 

- **RPM (Requests Per Minute)** : The maximum number of requests initiated per minute. The calculation scope is the sum of the total number of requests from all API Keys under a single account when calling the same model.

- **TPM (Tokens Per Minute)** : The maximum number of Tokens that can be interacted with per minute. The calculation scope is the sum of the total number of requested Tokens for all API Keys under a single account when calling the same model.

<br></br>

### Text Generation Model

- `mimo-v2.5-pro` and `mimo-v2.5` **were officially deprecated at 10:00 (Beijing time) on October 21,2026. It is recommended to switch to the new version of the models as soon as possible. For details, please refer to** [**Model Deprecation**](https://mimo.mi.com/docs/zh-CN/updates/deprecate)**.**

<table>

<thead>
<tr>
<th>**Model ID (Model ID)** </th>
<th>**Capability Support**</th>
<th>**Length Limit (token)** </th>
<th>**Rate Limiting**</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.6-pro`<br />`mimo-v2.6-flash`</td>
<td rowspan="2"><ul><li>**Full-modal Understanding**</li><li>Text Generation</li><li>Deep Thinking</li><li>Streaming Output</li><li>Function Call</li><li>Structured Output</li><li>Web Search</li></ul></td>
<td>Context Window: 1M<br />Maximum Output: 128K</td>
<td>Maximum RPM: 100<br />Maximum TPM: 10M</td>
</tr>
<tr>
<td>`mimo-v2.6-pro-ultraspeed`</td>
<td>Context Window: 1M<br />Maximum Output: 128K</td>
<td>Customized services available, please [contact us](https://mimo.mi.com/platform/console/support/tickets/create?userId=2451887661)</td>
</tr>
</tbody>
</table>

<br></br>

### Automatic Speech Recognition (ASR) Model 

<table>

<thead>
<tr>
<th>**Model ID**</th>
<th>**Capability Support**</th>
<th>**Length Limit (token)** </th>
<th>**Rate Limiting**</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.5-asr`</td>
<td>Speech Recognition</td>
<td>Context Window: 8k<br />Maximum Output: 2k </td>
<td>Maximum RPM: 100<br />Maximum TPM: 10k</td>
</tr>
</tbody>
</table>

<br></br>

### Text-to-Speech (TTS) Model

<table>

<thead>
<tr>
<th>**Model ID (Model ID)** </th>
<th>**Capability Support**</th>
<th>**Length Limit (token)** </th>
<th>**Rate Limiting**</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.5-tts`</td>
<td>Speech Synthesis</td>
<td rowspan="3">Context Window: 8K<br />Maximum Output: 8K </td>
<td rowspan="3">Maximum RPM: 100<br />Maximum TPM: 10M</td>
</tr>
<tr>
<td>`mimo-v2.5-tts-voiceclone`</td>
<td>Speech Synthesis<br />Timbre Cloning</td>
</tr>
<tr>
<td>`mimo-v2.5-tts-voicedesign`</td>
<td>Speech Synthesis<br />Timbre Design</td>
</tr>
</tbody>
</table>

<br></br>

### Quick Selection Guide

<table>

<thead>
<tr>
<th>Requirement Scenario</th>
<th>Recommendation Model</th>
</tr>
</thead>
<tbody>
<tr>
<td>Complex projects, long-term tasks, high-value work, cybersecurity and scientific research requirements</td>
<td>`mimo-v2.6-pro`</td>
</tr>
<tr>
<td>Frequent Calls and Large-Scale Tasks in Professional Office Scenarios</td>
<td>`mimo-v2.6-flash`</td>
</tr>
<tr>
<td>Production scenarios with strong real-time interaction and sensitivity to response speed</td>
<td>`mimo-v2.6-pro-ultraspeed`</td>
</tr>
<tr>
<td>Speech-to-Text (supports Chinese and English)</td>
<td>`mimo-v2.5-asr`</td>
</tr>
<tr>
<td>Text-to-Speech (Standard Preset Voice)</td>
<td>`mimo-v2.5-tts`</td>
</tr>
<tr>
<td>Voice Cloning (Upload Audio Sample)</td>
<td>`mimo-v2.5-tts-voiceclone`</td>
</tr>
<tr>
<td>Custom Timbre Design</td>
<td>`mimo-v2.5-tts-voicedesign`</td>
</tr>
</tbody>
</table>
