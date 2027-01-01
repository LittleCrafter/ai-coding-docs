# Cherry Studio Configuration

**Pay-as-you-go MiMo API** and **Token Plan** both support Cherry Studio. Refer to this guide for configuration and usage.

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

## Install Cherry Studio

Cherry Studio is a desktop AI client that supports multi-model conversations.

- Official website: https://www.cherry-ai.com

- Github: https://github.com/CherryHQ/cherry-studio

## Configure Basic Settings

**1.**  **Find provider** `Xiaomi MiMo`

Click the settings icon in the upper right corner, go to the Model Services page, and search for `Xiaomi MiMo` in the search box.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/CZhDbutx9o7LeYxOjEoc0RBQnxe.png)

**2.**  **Configure basic settings**

**Pay-as-you-go MiMo API**

Since the `Xiaomi MiMo` model service is already provided by Cherry Studio officially, you only need to provide the API Key obtained through this method. Keep the API Host unchanged.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/IfjXbN3Tcozm8MxS9XTcDWoDnLf.png)

**Token Plan**

After successfully subscribing to Token Plan, replace with the dedicated Token Plan API Key and API Host (BASE_URL).

Token Plan is temporarily unavailable in Agent mode.

## Use Cherry Studio

Select the model you need to use from the model list, and you can have a normal conversation.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/QXSmbNqVlohMGExFuqfcvjrHnwc.png)

### Enable Thinking Mode (Optional)

Click assistant settings and add a custom parameter: `"thinking": {"type": "enabled"}`.

You can also adjust temperature, context window, and other parameters as needed.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/M7Fpb4Gn4omCO4xCbmTcvzFwnKg.png)

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/NHoTbq2eoo1EVfxkrFRcMy8wnNe.png)
