# Chatbox AI Configuration

**Pay-as-you-go MiMo API** and **Token Plan** both support Chatbox AI, and you may refer to this article for configuration and usage instructions.

## Preliminary Work

### Obtain Credentials

Two usage modes are supported, but the methods for obtaining the corresponding credentials vary.

<table>

<thead>
<tr>
<th>Usage</th>
<th>Description</th>
<th>Acquisition Method (the following BASE_URL and API Key are for reference only)</th>
</tr>
</thead>
<tbody>
<tr>
<td>Pay-as-you-go API calls</td>
<td>Pay-as-you-go pricing, ideal for light usage</td>
<td><ul><li>BASE_URL<ul><li>OpenAI Compatible Protocol: `https://api.xiaomimimo.com/v1`</li></ul></li><li>API Key<ul><li>Format: `sk-xxxxx`</li></ul></li></ul><br />Go to [API Keys ](https://mimo.mi.com/platform/console/api-keys)to create an API Key</td>
</tr>
<tr>
<td>Token Plan</td>
<td>Fixed subscription fee, with call volume limited by the selected plan</td>
<td><ul><li>BASE_URL<ul><li>OpenAI Compatible Protocol: `https://token-plan-cn.xiaomimimo.com/v1`</li></ul></li><li>API Key<ul><li>Format (Individual): `tp-xxxxx`</li><li>Format (Team): `ttp-xxxxx`</li></ul></li></ul><br />After successful subscription, go to [Token Plan ](https://mimo.mi.com/platform/console/plan-manage)to get your exclusive Base URL and API Key</td>
</tr>
</tbody>
</table>

## Install Chatbox AI

Chatbox AI is an AI Client application and intelligent assistant that supports multi-model conversations.

- Official Website Download: https://chatboxai.app/zh#download

- Github: https://github.com/chatboxai/chatbox

## Configure Basic Information

1. Go to "Settings" → "Model Providers" → "Add".

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/YK1HbhUGeoVvmCxCd8Gc33CDnPf.png)

2. Search for and select "Xiaomi MiMo".

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/C4Odb3SnYo1A0Cxufd1cp0fFnle.png)

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/UH5vbI3HIouo8AxXNRrcjjg4nBb.png)

3. Fill in the API key: when using the pay-as-you-go API, only enter the API Key and keep the API host unchanged; when using the Token Plan, replace both the API Key and the API host with the exclusive values displayed on the package Console.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/XBZWbJAufouhVQxnPbBcSVdfnOt.png)

4. Click the "Check" button on the right side of the API Key. After the test succeeds, select a model from the model list to start a conversation or enable the working mode.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/OyWpbwTMAoV8JTxMgkLcBCPYn0d.png)
