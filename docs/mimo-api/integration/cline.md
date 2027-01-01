# Cline Configuration

**Pay-as-you-go MiMo API** and **Token Plan** both support Cline. Refer to this guide for configuration and usage.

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

## Use Cline CLI

### Install Cline CLI

**Prerequisites:**  Node.js 20 or later is required (Node.js 22 recommended).

**Installation command:** 

```bash
npm install -g cline
```

**Verify installation (if a version number is displayed, the installation was successful):** 

```bash
cline --version
```

### Configure Basic Settings

Cline CLI uses the `cline auth` command to configure API providers. Run the following command to configure MiMo model:

```bash
cline auth -p openai -k MIMO_API_KEY -b BASE_URL -m mimo-v2.6-pro
```

Parameter descriptions:

- `-p openai`: Select OpenAI-compatible provider

- `-k`: Enter the API Key obtained from the corresponding usage method

- `-b`: Enter the BASE_URL obtained from the corresponding usage method

- `-m`: Enter the model ID, e.g. `mimo-v2.6-pro`

For more detailed configuration information, visit the [Cline CLI Official Documentation](https://docs.cline.bot/cline-cli/cli-reference).

You can also configure via the interactive wizard by running `cline auth` and following the prompts.

### Use Cline CLI

After completing the configuration, open a new terminal and run the following command to start Cline CLI.

> If you prefer the classic terminal interface, select `Exit` and run `cline --tui` to return to the familiar command-line environment.

```bash
cline
```

After starting, you can use MiMo models in Cline CLI.

## Use Cline IDE Plugin

### Install Plugin

Search for and install the **Cline** plugin in the VS Code Extensions marketplace.

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/NDc4bUVoUotWXgx28ghcCoG7nRb.png)

### Configure Basic Settings

Open the Cline plugin in VS Code and fill in the following configuration:

- Required settings:

   - **API Provider**: Select `OpenAI Compatible`

   - **Base URL**: Fill in the BASE_URL obtained through the corresponding usage method

   - **API Key**: API Key obtained from the corresponding usage method

   - **Model ID**: Enter the model name `mimo-v2.6-pro`

- Optional settings:

   - Set **Context Window Size** to `1048576`

   - Set **Temperature** to `1.0`, adjustable based on task requirements

Other parameters not mentioned can be adjusted as needed.

### Use Cline Plugin

After successful configuration, enter your request in the input box, for example to generate code:

![](https://aistudio-cdn.xiaomimimo.com/xiaomimimo-static/mimo-docs-figures/display/ALYmbrBaEoyUztxcoHVcBVLLnfb.png)
