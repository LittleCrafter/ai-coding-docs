# Kilo Code Configuration

**Pay-as-you-go MiMo API** and **Token Plan** both support Kilo Code. Refer to this guide for configuration and usage.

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

When Kilo Code uses MiMo under the Anthropic protocol, since the assistant containing tool calls is missing `reasoning_content`, the API will return a 400 error. For details, see [Multi-turn Conversation Pass-through Requirements](../quick-start/usage-guide/text-generation/deep-thinking.md#:~:text=.-,Multi%2Dturn%20Conversation%20Pass%2Dthrough%20Requirements,-When%20deep%20thinking).

## Use Kilo Code CLI

### Install Kilo Code CLI

Node.js 18 or later is required.

**Installation command:** 

```bash
npm install -g @kilocode/cli
```

**Verify installation (success if version number is displayed):** 

```bash
kilocode --version
```

### Configure Basic Settings

Edit or create the `config.json` configuration file at the following paths:

- **macOS/Linux**: `~/.config/kilo/config.json`

- **Windows**: `User Directory\.config\kilo\config.json`

Copy the following content into the configuration file (replace `BASE_URL` and `MIMO_API_KEY` as needed):

```bash
{
  "$schema": "https://kilo.ai/config.json",
  "disabled_providers": [],
  "provider": {
    "mimo": {
      "name": "MiMo",
      "npm": "@ai-sdk/openai-compatible",
      "models": {
        "mimo-v2.6-pro": {
          "name": "mimo-v2.6-pro",
          "options": {
            "thinking": {
              "type": "enabled"
            }
          }
        }
      },
      "options": {
        "apiKey": "MIMO_API_KEY",
        "baseURL": "BASE_URL"
      }
    }
  },
  "permission": {
    "bash": "allow"
  }
}
```

For more detailed configuration information, visit the [Kilo Code CLI Official Documentation](https://kilo.ai/docs/cli).

### Use Kilo Code CLI

After completing the above configuration, open a new terminal and run the following command to start Kilo Code CLI:

```bash
kilocode
```

Once started, enter `/models` to switch models, and you can use MiMo models in Kilo Code CLI.

## Use Kilo Code IDE Plugin

### Install Plugin

Search for and install the **Kilo Code** plugin in the VS Code Extensions marketplace.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/LwoAbbDLOo5YtextdBGcnmwUnpd.png)

### Configure a Predefined Provider (Recommended)

Click Providers --> Show more providers, search for `Xiaomi`, select the corresponding Provider, and fill in the API Key.

When using the **Xiaomi Token Plan**, you need to select the Provider corresponding to the Base URL displayed on the [Token Plan](https://mimo.mi.com/platform/console/plan-manage) page.

- `https://token-plan-cn.xiaomimimo.com/*`: Xiaomi Token Plan (China)

- `https://token-plan-sgp.xiaomimimo.com/*`: Xiaomi Token Plan (Singapore)

- `https://token-plan-ams.xiaomimimo.com/*`: Xiaomi Token Plan (Europe)

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/FHKXbyRaMoX4C0x3jiEcjuKInVh.png)

### Configure a Custom Provider

Fill in the relevant information according to the following configuration.

**1.**  **Select Custom Provider**

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/EVQHbk7Zlo8XnQxNXT0c4VZAneh.png)

**2.**  **Fill in configuration details**

- **Provider ID** and **Display name**: Fill in as needed

- **Base URL**: Enter the BASE_URL obtained from your usage method

- **API Key**: Enter the API Key obtained from your usage method

- **Models**: Add as needed, e.g. `mimo-v2.6-pro`

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/DdUBbS2OHoBJb7xQuHZcF8zmngc.png)

Other unmentioned parameters can be adjusted as needed.

### Use Kilo Code Plugin

After successful configuration, switch to the configured model and enter your requirements in the input box to start using.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/Se1ZbimQhonqsoxJYEecFOY5npB.png)

## FAQ

### When verifying installation on Windows, I encounter the following error. How to resolve? 

> It seems that your package manager failed to install the right version of the Kilo CLI for your platform. You can try manually installing "@kilocode/cli-windows-x64" or "@kilocode/cli-windows-x64-baseline" package

Run the command `npm install -g @kilocode/cli-windows-x64` as suggested to resolve the issue.
