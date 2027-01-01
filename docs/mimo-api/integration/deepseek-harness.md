# DeepSeek Harness Configuration

**Pay-as-you-go MiMo API** and **Token Plan** both support  DeepSeek Harness. Refer to this guide for configuration and usage.

**Note**

As of version `V0.2.1-rc.2`, we have observed that the **default reasoning level for the built-in MiMo provider in DeepSeek Harness disables thinking capability, which impacts MiMo’s quality and performance.** 

Under the previous configuration, this default policy automatically turned off thinking. **Starting from 2026-10-26 UTC+8, thinking capability will be enforced.**  Users affected by this change are advised to start a new session.

## Prerequisites

### Obtain Credentials 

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
<td><ul><li>BASE_URL<ul><li>OpenAI Compatibility Protocol: `https://api.xiaomimimo.com/v1`</li></ul></li><li>API Key<ul><li>Format: `sk-xxxxx`</li></ul></li></ul><br />Go to [API Keys](https://mimo.mi.com/platform/console/api-keys) to create an API Key</td>
</tr>
<tr>
<td>Token Plan</td>
<td>Fixed subscription fee, with limited calls based on the package</td>
<td><ul><li>BASE_URL<ul><li>OpenAI Compatibility Protocol: `https://token-plan-cn.xiaomimimo.com/v1`</li></ul></li><li>API Key<ul><li>Format (Individual): `tp-xxxxx`</li><li>Format (Team): `ttp-xxxxx`</li></ul></li></ul><br />After successful subscription, go to [Token Plan](https://mimo.mi.com/platform/console/plan-manage) to obtain the exclusive Base URL and API Key </td>
</tr>
</tbody>
</table>

## Install and start DeepSeek Harness

### Desktop

Go to the [DeepSeek Harness website](https://www.deepseek.com/en/harness/) to download the macOS (Apple silicon) or Windows (64-bit) installer, then open it after installation.

## Add a model provider

**1. Click Settings → Models → Add model provider, then select Third-party model provider**

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/Tbembw7gjomC2uxJEKfclrw1nJg.png)

**2. Select the provider that matches your credential type, then enter its API key**

> When you select `xiaomi`, the Base URL is prefilled with the pay-as-you-go API endpoint; enter the corresponding API key. For Token Plan, select `xiaomi-token-plan-cn` / `-sgp` / `-ams` according to your subscription region.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/W03kbZhNqoyiagxHWD3cd3VQnef.png)

**3. Expand Customized settings and click Fetch available models; select the models you need, then click Save**

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/TcLTbs7cGonRTRxWk5ycJ1YHnbf.png)

## Use MiMo models

Click the model selector in the input box to switch MiMo models; Click Reasoning levels to switch the thinking level.

Selecting `Default` turns thinking off. We recommend switching to `Low`, `Medium`, or `High` for better results.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/KyyLbeoRNoPbT9xq5nAc2fZ7nte.png)
