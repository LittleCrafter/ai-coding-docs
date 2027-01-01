# Rate Limit

This page lists all the models currently supported by the Xiaomi MiMo API Open Platform and their rate-limiting quotas, helping you plan your request frequency before integration. 

### Rate Limiting Instructions

The platform sets a model concurrency limit for each account. When the server load is high, response delays or ` 429 ` error may occur. We recommend that you plan your request frequency reasonably and implement request retry and backoff strategies in high-concurrency scenarios to avoid triggering rate limits. 

- **RPM (Requests Per Minute)** : The maximum number of requests initiated per minute. The calculation scope is the sum of the total number of requests from all API Keys under a single account when calling the same model.

- **TPM (Tokens Per Minute)** : The maximum number of Tokens that can be interacted with per minute. The calculation scope is the sum of the total number of requested Tokens for all API Keys under a single account when calling the same model.

### Text Generation Model

<table>

<thead>
<tr>
<th>Model ID</th>
<th>RPM</th>
<th>TPM</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.6-pro`</td>
<td>100</td>
<td>10M</td>
</tr>
<tr>
<td>`mimo-v2.6-flash`</td>
<td>100</td>
<td>10M</td>
</tr>
<tr>
<td>`mimo-v2.6-pro-ultraspeed`</td>
<td colspan="2">Reserved quota ([contact us](https://mimo.mi.com/platform/console/support/tickets/create?userId=2451887661) for more)</td>
</tr>
</tbody>
</table>

### Automatic Speech Recognition Model (ASR) 

<table>

<thead>
<tr>
<th>Model ID</th>
<th>RPM</th>
<th>TPM</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.5-asr`</td>
<td>100</td>
<td>10K</td>
</tr>
</tbody>
</table>

### Text-to-Speech (TTS) Model

<table>

<thead>
<tr>
<th>Model ID</th>
<th>RPM</th>
<th>TPM</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.5-tts`</td>
<td>100</td>
<td>10M</td>
</tr>
<tr>
<td>`mimo-v2.5-tts-voiceclone`</td>
<td>100</td>
<td>10M</td>
</tr>
<tr>
<td>`mimo-v2.5-tts-voicedesign`</td>
<td>100</td>
<td>10M</td>
</tr>
</tbody>
</table>
