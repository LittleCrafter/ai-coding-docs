# CodeBuddy Configuration

**Pay-as-you-go MiMo API** and **Token Plan** both support CodeBuddy. Refer to this guide for configuration and usage.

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

## Use CodeBuddy IDE

### Install CodeBuddy

Visit the [CodeBuddy website](https://www.codebuddy.ai/home) to download and install the IDE, which supports major operating systems (Windows, macOS).

### Configure MiMo Model

**1. Configure Custom Model**

Create or modify the configuration file `models.json` to add custom models. Example configuration:

- **macOS:**  `~/.codebuddy/models.json`

- **Windows:**  `User Directory\.codebuddy\models.json`

`BASE_URL` and `MIMO_API_KEY` should be modified according to your credential acquisition method.

```json
{
  "models": [
    {
      "id": "mimo-v2.6-pro",
      "name": "mimo-v2.6-pro",
      "vendor": "MiMo",
      "apiKey": "MIMO_API_KEY",
      "url": "BASE_URL/chat/completions",
      "supportsToolCall": true,
      "supportsImages": true
    },
    {
      "id": "mimo-v2.6-flash",
      "name": "mimo-v2.6-flash",
      "vendor": "MiMo",
      "apiKey": "MIMO_API_KEY",
      "url": "BASE_URL/chat/completions",
      "supportsToolCall": true,
      "supportsImages": true
    }
  ]
}
```

**2. View and Switch Models**

After configuration, turn off `Auto mode` and open the model list to see the configured MiMo models.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/WI2lblKSeo1O4kxSL4ucFwPPn2f.png)

### Use MiMo Model

Select the configured model to start conversations, coding, and other operations.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/Smtkbx6rYohJJ7xjG5ic18mhndI.png)

## Use CodeBuddy IDE Plugin

### Install Plugin

Search for `Tencent Cloud CodeBuddy` in the VS Code extension marketplace and install the plugin.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/EjBkbNws4ox1B8xpW6lcKMAOn7f.png)

### Configure MiMo Model

Refer to the `models.json` configuration file in the "Use CodeBuddy IDE" section. If previously configured, it will be automatically loaded.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/FDBtbBSaDoa70Bx2vBBcHNEynPg.png)

## Use CodeBuddy CLI

### Install CodeBuddy CLI

**Install via npm (requires Node.js 18.20 or newer):** 

```bash
npm install -g @tencent-ai/codebuddy-code
```

**Verify installation (if a version number is displayed, the installation was successful):** 

```bash
codebuddy --version
```

### Configure MiMo Model

The `BASE_URL` and `API Key` for **Pay-as-you-go MiMo API** and **Token Plan** are different. Please configure accordingly.

Refer to the `models.json` configuration file in the "Use CodeBuddy IDE" section. If previously configured, it will be automatically loaded.

### Use CodeBuddy CLI

After configuration, navigate to your project directory and run:

```bash
codebuddy
```

After startup, use `/model` to view or switch models, and `/status` to check the current model.

## FAQ

### Model not appearing in the dropdown after configuration? 

- Check if the JSON syntax is correct

- If the `availableModels` field is configured, ensure the model id is included
