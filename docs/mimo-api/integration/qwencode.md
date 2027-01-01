# Qwen Code Configuration

**Pay-as-you-go MiMo API** and **Token Plan** both support Qwen Code. Refer to this guide for configuration and usage.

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
<td><ul><li>BASE_URL<ul><li>OpenAI Compatibility Protocol: `https://api.xiaomimimo.com/v1`</li><li>Anthropic Compatibility Protocol: `https://api.xiaomimimo.com/anthropic`</li></ul></li><li>API Key<ul><li>Format: `sk-xxxxx`</li></ul></li></ul><br />Go to [API Keys](https://mimo.mi.com/platform/console/api-keys) to create an API Key</td>
</tr>
<tr>
<td>Token Plan</td>
<td>Fixed subscription fee, with limited calls based on the package</td>
<td><ul><li>BASE_URL<ul><li>OpenAI Compatibility Protocol: `https://token-plan-cn.xiaomimimo.com/v1`</li><li>Anthropic Compatibility Protocol: `https://token-plan-cn.xiaomimimo.com/anthropic`</li></ul></li><li>API Key<ul><li>Format (Individual): `tp-xxxxx`</li><li>Format (Team): `ttp-xxxxx`</li></ul></li></ul><br />After successful subscription, go to [Token Plan](https://mimo.mi.com/platform/console/plan-manage) to obtain the exclusive Base URL and API Key </td>
</tr>
</tbody>
</table>

## Use Qwen Code CLI

### Install Qwen Code CLI

**Installation commands:** 

- macOS/Linux

   ```bash
   bash -c "$(curl -fsSL https://qwen-code-assets.oss-cn-hangzhou.aliyuncs.com/installation/install-qwen.sh)" -s --source bailian
   ```

- Windows

   ```bash
   curl -fsSL -o %TEMP%\install-qwen.bat https://qwen-code-assets.oss-cn-hangzhou.aliyuncs.com/installation/install-qwen.bat && %TEMP%\install-qwen.bat --source bailian
   ```

**Verify the installation (a version number output indicates success):** 

```bash
qwen --version
```

### Configure Settings

**1.**  **Select API Key -> Custom API Key to enter custom configuration**

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/KFCmbZCRkoH1IOxx6x0cEzcEnAc.png)

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/AlRibRrhIoD2S3x3YhRcS4JFnSd.png)

**2.**  **Edit the configuration file**

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/XPfhbXATyoSJcOx4EsaclpSTnYc.png)

For more detailed configuration information, visit the [Qwen Code official configuration documentation](https://qwenlm.github.io/qwen-code-docs/en/users/configuration/model-providers/).

Edit or create the `settings.json` file at the following path:

- macOS/Linux: `~/.qwen/settings.json`

- Windows: `User directory\.qwen\settings.json`

Copy the following content into the configuration file (replace with your actual settings when using):

When configuring basic information, you need to first check if the `MIMO_API_KEY` environment variable exists. If it does, please clear it or replace the value with the API Key obtained through the corresponding usage method.

```bash
{
  "env": {
    "MIMO_API_KEY": "MIMO_API_KEY"
  },
  "modelProviders": {
    "openai": [
      {
        "id": "mimo-v2.6-pro",
        "name": "mimo-v2.6-pro",
        "baseUrl": "BASE_URL",
        "envKey": "MIMO_API_KEY"
      }
    ]
  },
  "security": {
    "auth": {
      "selectedType": "openai"
    }
  },
  "model": {
    "name": "mimo-v2.6-pro"
  },
  "$version": 3
}
```

### Use Qwen Code CLI

After completing the above configuration, open a new terminal and run the following command to start Qwen Code CLI:

```bash
qwen
```

Once started, you can use MiMo models in Qwen Code CLI.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/DZQYb5P6EoqfmAxCScDcRIkwnWc.png)

## Use the Qwen Code IDE Plugin

### Install the Plugin

Search for and install the **Qwen Code Companion** plugin from the VS Code Extensions marketplace.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/Fe4qbzUcnoJswXxiLw0cgpcBncb.png)

### Configure Settings

Follow the same steps as described in the Qwen Code CLI configuration section above.

### Use the Qwen Code Plugin

Click the Qwen Code icon in the top-right corner to open the dialog.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/TZEyb0zIDodYvgxHbqscutfAnff.png)

Type or click `/`, then select `Switch model` to change the model.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/VQftbMiUKoFYYWx2Xsycbj0FnGf.png)
