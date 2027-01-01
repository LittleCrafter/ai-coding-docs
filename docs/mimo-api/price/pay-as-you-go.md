# API Pricing

**Pay-as-you-go for the Xiaomi MiMo API uses the ordinary API Key of the Open Platform and consumes the account balance based on the actual Token usage, which is not interoperable with the Token Plan package quota.** 

**Billing Instructions** 

- Billing Unit: China：RMB / M tokens;  Overseas: dollar / M tokens

- Cache Hit: When the requested prefix content hits the Prompt Cache, it will be billed according to the cached hit price.

- Cache Write: Limited-time Free

- ASR series models are billed based on the duration of the input audio: duration statistics are accurate to the second, and ultimately converted to hourly billing

- Internet search is billed independently based on the number of calls and is not included in the Token price

### Domestic Pricing of the Model

**Language Models**

<table>

<thead>
<tr>
<th>**Inference Type**</th>
<th>**Model Name**</th>
<th>**Input (Cache Hit)** </th>
<th>**Input (Cache Miss)** </th>
<th>**Output**</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="3">**Real-time API**</td>
<td>`mimo-v2.6-pro`</td>
<td>¥0.025</td>
<td>¥3.00</td>
<td>¥6.00</td>
</tr>
<tr>
<td>`mimo-v2.6-flash`</td>
<td>¥0.02</td>
<td>¥1.00</td>
<td>¥2.00</td>
</tr>
<tr>
<td>`mimo-v2.6-pro-ultraspeed`</td>
<td>¥0.25</td>
<td>¥30.00</td>
<td>¥60.00</td>
</tr>
<tr>
<td rowspan="2">**Batch API**</td>
<td>`mimo-v2.6-pro`</td>
<td>¥0.0125</td>
<td>¥1.50</td>
<td>¥3.00</td>
</tr>
<tr>
<td>`mimo-v2.6-flash`</td>
<td>¥0.01</td>
<td>¥0.50</td>
<td>¥1.00</td>
</tr>
</tbody>
</table>

> Not support batch API: `mimo-v2.6-pro-ultraspeed`

**ASR Series**

<table>

<thead>
<tr>
<th>**Model Name**</th>
<th>**Input audio duration**</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.5-asr`</td>
<td>¥0.5 /h</td>
</tr>
</tbody>
</table>

**TTS Series**

Free for a limited time: `mimo-v2.5-tts`, `mimo-v2.5-tts-voiceclone`, `mimo-v2.5-tts-voicedesign` 

<br></br>

### Overseas Pricing of the Model 

**Language Models**

<table>

<thead>
<tr>
<th>**Inference Type**</th>
<th>**Model Name**</th>
<th>**Input (Cache Hit)** </th>
<th>**Input (Cache Miss)** </th>
<th>**Output**</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="3">**Real-time API**</td>
<td>`mimo-v2.6-pro`</td>
<td>$0.0036</td>
<td>$0.435</td>
<td>$0.87</td>
</tr>
<tr>
<td>`mimo-v2.6-flash`</td>
<td>$0.0028</td>
<td>$0.14</td>
<td>$0.28</td>
</tr>
<tr>
<td>`mimo-v2.6-pro-ultraspeed`</td>
<td>$0.036</td>
<td>$4.35</td>
<td>$8.7</td>
</tr>
<tr>
<td rowspan="2">**Batch API**</td>
<td>`mimo-v2.6-pro`</td>
<td>$0.0018</td>
<td>$0.2175</td>
<td>$0.435</td>
</tr>
<tr>
<td>`mimo-v2.6-flash`</td>
<td>$0.0014</td>
<td>$0.07</td>
<td>$0.14</td>
</tr>
</tbody>
</table>

> Not support batch API: `mimo-v2.6-pro-ultraspeed`

**ASR Series**

<table>

<thead>
<tr>
<th>**Model Name**</th>
<th>**Input audio duration**</th>
</tr>
</thead>
<tbody>
<tr>
<td>`mimo-v2.5-asr`</td>
<td>$0.074 /h</td>
</tr>
</tbody>
</table>

**TTS Series**

Free for a limited time: `mimo-v2.5-tts`, `mimo-v2.5-tts-voiceclone`, `mimo-v2.5-tts-voicedesign`

<br></br>

### Pricing for Web Search Plugins 

<table>

<thead>
<tr>
<th>**Service Item**</th>
<th>**Price**</th>
<th>**Description**</th>
</tr>
</thead>
<tbody>
<tr>
<td>Domestic Internet Connectivity Service</td>
<td>¥16 /1000 times</td>
<td>Includes web search and web parsing, used for searching relevant content in domestic regional network connections </td>
</tr>
<tr>
<td>Overseas Internet Connectivity Service </td>
<td>$5 /1000 times</td>
<td>Includes web search and web parsing, used for networked search of relevant content in overseas regions </td>
</tr>
</tbody>
</table>
