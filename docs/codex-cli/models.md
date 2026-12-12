# Models

> For the complete documentation index, see [llms.txt](https://learn.chatgpt.com/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

Choosing a model is about finding the right balance of speed, cost, and capability
for your task. Sometimes you need a quick first draft. Other times, a complex
problem calls for more careful reasoning. This guide introduces our latest
models, shows where each one shines, and helps you find a starting point for
your work.

See the replacement models for [GPT-5.6 Sol and
  Terra](#gpt-56-sol-and-terra-retirement) and [GPT-5.5](#gpt-55-retirement).

**Surface: Desktop app**

<a id="app-choose-a-model"></a>

## Choose a model

In Work or Codex in the ChatGPT desktop app, use the model and reasoning control
beneath the composer to choose an available model and adjust its reasoning effort.
If you see the Power slider, open **Advanced** to choose a specific model,
such as GPT-6.3 Astra.

**Reasoning effort** guides how much work the model puts into thinking through
your request. Higher effort can improve results for complex tasks, but it takes
longer and uses more tokens. Start with the default effort and increase it when
the task needs deeper planning or analysis.

**Ultra** mode goes
beyond a single-agent run. It uses
[subagents](./agent-configuration/subagents.md) to accelerate complex work,
making it useful for larger tasks that can be split across subagents.

With GPT-6.3 Astra, use [Persistent mode](./long-running-work.md#app-use-persistent-mode)
when you want Codex to work through several stages of a task on its own.

**Surface: Web**

<a id="web-choose-a-model"></a>

## Choose a model

These recommendations apply to **ChatGPT Work** on the web. Use the
model and reasoning control beneath the composer to choose an available model
and adjust its reasoning effort.

**Reasoning effort** guides how much work the model puts into thinking through
your request. Higher effort can improve results for complex tasks, but it takes
longer and uses more tokens. Start with the default effort and increase it when
the task needs deeper planning or analysis.

**Ultra** mode goes
beyond a single-agent run. It uses
[subagents](./agent-configuration/subagents.md) to accelerate complex work,
making it useful for larger tasks that can be split across subagents.

**Surface: CLI**

<a id="cli-choose-a-model"></a>

## Choose a model

GPT-6.1 Terra requires Codex CLI 0.159.0 or later. To use it, run
`codex -m gpt-6.1-terra`.

In an interactive CLI session, use `/model` to switch models or adjust
reasoning effort. If GPT-6.3 Astra appears in the list, you can start a session
with `codex -m gpt-6.3-astra`. To start Codex with Sol, use `--model` or its `-m` alias:

```bash
codex --model gpt-6.2-sol
```

The same option works with non-interactive runs. For example:

```bash
codex exec -m gpt-6.2-sol "Review the current changes"
```

**Reasoning effort** guides how much work the model puts into thinking through
your request. Higher effort can improve results for complex tasks, but it takes
longer and uses more tokens. Start with the default effort and increase it when
the task needs deeper planning or analysis.

**Ultra** mode goes
beyond a single-agent run. It uses
[subagents](./agent-configuration/subagents.md) to accelerate complex work,
making it useful for larger tasks that can be split across subagents.

**Surface: IDE extension**

<a id="ide-choose-a-model"></a>

## Choose a model

Use the model switcher below the composer to choose an available model and
reasoning effort.

**Reasoning effort** guides how much work the model puts into thinking through
your request. Higher effort can improve results for complex tasks, but it takes
longer and uses more tokens. Start with the default effort and increase it when
the task needs deeper planning or analysis.

**Ultra** mode goes
beyond a single-agent run. It uses
[subagents](./agent-configuration/subagents.md) to accelerate complex work,
making it useful for larger tasks that can be split across subagents.

This example shows the Power slider for a ChatGPT Work account with access to
  GPT-6.3 Astra and GPT-6.2 Sol. The starting model and effort can vary by plan
  and workspace. Move the Power slider toward **Smarter** for deeper reasoning
  or **Faster** for faster, lower-cost work. Open **Advanced** to choose a
  specific model or reasoning effort from the options available to your account.

<a id="recommended-models"></a>
<a id="other-models"></a>
<a id="deprecated-codex-models"></a>
<a id="configure-your-default-local-model"></a>
<a id="choose-a-model-for-cloud-tasks"></a>

<a id="app-recommended-models"></a>
<a id="web-recommended-models"></a>
<a id="cli-recommended-models"></a>
<a id="ide-recommended-models"></a>

## Recommended models

If [GPT-6.3 Astra](./whats-new/gpt-63-astra.md) appears in your model picker,
choose it for demanding work across code, apps, or research. In Codex, try
Astra to trace a bug across services, fix it, and test the change.

Choose GPT-6.2 Sol for everyday coding, writing, and work across several sources.
GPT-6.1 Terra is a fast, efficient choice for writing, visual understanding, and
computer use. Luna suits focused, repeatable tasks.

These recommendations apply to ChatGPT Work and Codex. For Chat availability, see [models in ChatGPT](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt) in the Help Center.

<a id="app-compare-models"></a>

### `GPT-6.3 Astra`

Build a screen from a mockup, refine an animation to match a storyboard, or check a study’s assumptions against its data.

- **ChatGPT Work**: Web, mobile, and desktop
- **Codex**: App and CLI
- **Default context in Codex**: 272,000 tokens

### `GPT-6.2 Sol`

Use GPT-6.2 Sol for everyday tasks like editing code, drafting a report, or turning project notes into a plan.

- **ChatGPT Work**: Web, mobile, and desktop
- **Codex**: App and CLI
- **Default context in Codex**: 500,000 tokens

<a id="gpt-61-sol"></a>
<a id="gpt-6.1-sol"></a>

<a id="app-additional-models"></a>
<a id="web-additional-models"></a>
<a id="cli-additional-models"></a>
<a id="ide-additional-models"></a>

### Additional models

### `GPT-6.2 Astra`

An earlier Astra model for complex coding and research tasks.

- **ChatGPT Work**: Web, mobile, and desktop
- **Codex**: App and CLI
- **Default context in Codex**: 272,000 tokens

### `gpt-6-astra`

Combine reasoning and computer use to tackle complex work across code, apps, and research.

- **ChatGPT desktop app**: Supported
- **ChatGPT web**: Supported
- **Codex CLI**: Supported
- **Codex IDE extension**: Supported
- **ChatGPT Credits**: Supported
- **API Access**: Supported

### `gpt-6.1-sol`

An earlier Sol model with a default context window of 500,000 tokens in Codex and ChatGPT Work.

- **Work and Codex in the desktop app**: Supported
- **ChatGPT Work on the web**: Supported
- **Codex CLI**: Supported
- **Codex IDE extension**: Supported
- **ChatGPT Credits**: Supported
- **API Access**: Supported

<a
  id="gpt-61-terra"
  data-codex-legacy-anchor
  className="block scroll-mt-24"
></a>

### `gpt-6.1-terra`

A fast, efficient model for clear writing, visual understanding, and computer use. Try it for drafting proposals, interpreting charts, or working with information in an app.

- **Work and Codex in the desktop app**: Supported
- **ChatGPT Work on the web**: Supported
- **Codex CLI**: Supported
- **ChatGPT Credits**: Supported
- **API Access**: Supported

### `gpt-6-luna`

Our most efficient model for focused, high-volume tasks, including summarization, extraction, and focused coding.

- **Work and Codex in the desktop app**: Supported
- **ChatGPT Work on the web**: Supported
- **Codex CLI**: Supported
- **Codex IDE extension**: Supported
- **ChatGPT Credits**: Supported
- **API Access**: Supported

To increase the context window for GPT-6.3 Astra or GPT-6.2 Sol in Codex,
set `model_context_window` in
[`config.toml`](./config-file/config-advanced.md#model-reasoning-verbosity-and-limits).
The setting supports up to 872,000 tokens for either model.

See [supported plans and clients](./pricing.md#feature-availability),
[credit rates](./pricing.md#token-rates), and [ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) in the Help Center.

<a id="choosing-sol-terra-and-luna"></a>

<a id="choosing-astra-sol-and-luna"></a>
<a id="app-choosing-astra-sol-and-luna"></a>
<a id="web-choosing-astra-sol-and-luna"></a>
<a id="cli-choosing-astra-sol-and-luna"></a>
<a id="ide-choosing-astra-sol-and-luna"></a>

<a id="app-choosing-a-model"></a>
<a id="web-choosing-a-model"></a>
<a id="cli-choosing-a-model"></a>
<a id="ide-choosing-a-model"></a>

## Choosing a model

Start with a task you know well and compare the result with what you need.
Consider how long you're willing to wait, how much usage the task requires,
and the level of detail or judgment involved. You can change models as your
work changes.

<a id="app-where-each-model-shines"></a>
<a id="web-where-each-model-shines"></a>
<a id="cli-where-each-model-shines"></a>
<a id="ide-where-each-model-shines"></a>

### Where each model shines

- **GPT-6.3 Astra, for the hardest end-to-end work.** Choose Astra
  for tasks that need sustained reasoning across code,
  apps, or research. Give it the sources, constraints, and checks that define a
  useful result.
- **GPT-6.2 Sol, for everyday work.** Choose Sol to edit code, draft documents,
  or turn several sources into a plan.
- **GPT-6.1 Terra, for everyday writing and visual work.** Choose Terra for clear
  communication, interpreting images and screens, and completing tasks across
  supported apps. Try it for drafting proposals, reviewing visual materials,
  or filling out forms from source documents.
- **Luna, for clear, repeatable tasks.** Choose Luna for specific, high-volume
  tasks when you know what a good result looks like, such as extraction,
  classification, transformation, and structured summaries.

<a id="app-try-an-example"></a>
<a id="web-try-an-example"></a>
<a id="cli-try-an-example"></a>
<a id="ide-try-an-example"></a>

### Try an example

Use your own materials with these prompts, and tell ChatGPT what a useful
result should include.

| Model         | Task                                           | Example prompt                                                                                                                                                                        |
| ------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GPT-6.3 Astra | Work through a complex decision.               | "Compare these three vendor proposals against our requirements. Recommend an option, cite the evidence, and explain which assumptions could change your recommendation."              |
| GPT-6.2 Sol   | Bring several sources into a working document. | "Use this project brief, meeting notes, and timeline to draft an implementation plan. Identify dependencies, flag conflicting details, and list the decisions we still need to make." |
| GPT-6.1 Terra | Make sense of visual information.              | "Review these dashboard screenshots and summarize the main changes. Refer to the chart labels and values, and flag anything you can't read confidently."                              |
| Luna          | Organize information into a consistent format. | "Turn these meeting notes into a table of action items, owners, and due dates. Mark any missing owner or date as unspecified."                                                        |

Review the result against your source materials, especially names, numbers,
and details taken from images. For tasks on websites or in desktop apps, check
the [browser use](./browser.md) and [computer use](./computer-use.md) setup
requirements first.

<a id="app-pick-a-reasoning-effort"></a>
<a id="web-pick-a-reasoning-effort"></a>
<a id="cli-pick-a-reasoning-effort"></a>
<a id="ide-pick-a-reasoning-effort"></a>

### Pick a reasoning effort

For example, you might use a lower effort to rewrite a short email and a higher
effort to compare several proposals with competing requirements.

For GPT-6.3 Astra, try **Light** (`low` in configuration) for a quick first pass.
To generate tokens faster at the same effort, switch from Standard to
[Fast mode](./agent-configuration/speed.md#fast-mode).

For GPT-6.2 Sol, start with the effort your client selects and adjust it based
on the task. For Luna, start with **High**. For GPT-6
Astra, start with **Light** (`low` in configuration). Increase the effort for
tasks that need more planning, analysis, or checking.

- **Light** in the ChatGPT desktop app, ChatGPT Work on the web, and IDE extension, or **Low** in the
  CLI, suits quick, well-scoped tasks.
- **Medium** balances speed and depth for tasks that need more planning.
- **High** and **Extra High** suit difficult work with multiple steps, sources,
  or tradeoffs.

  [Learn more in our Model selection guide](./model-selection.md#how-to-think-about-models-and-reasoning-effort)

<a id="app-know-when-to-use-max-or-ultra"></a>
<a id="web-know-when-to-use-max-or-ultra"></a>
<a id="cli-know-when-to-use-max-or-ultra"></a>
<a id="ide-know-when-to-use-max-or-ultra"></a>

### Know when to use Max or Ultra

**Max** gives the selected model more time to reason about a single task. Use it
for the hardest problems, when depth matters more than speed or usage. If you
don't see Max in the ChatGPT desktop app, check your app settings.

**Ultra** uses [subagents](./agent-configuration/subagents.md) to handle
separate parts of a complex task in parallel. Choose it when you can divide the
work into meaningful parts. Most tasks do not need Max or Ultra.

GPT-6 Luna supports reasoning efforts up to **Max**, but not **Ultra**.

In the CLI, use `/model`, choose a model, then select **More reasoning…**
to see its supported Max or Ultra options.

If your model supports Ultra but it doesn't appear in the desktop app's model
slider, go to **Settings** > **Configuration**, then turn on
**Ultra in model picker slider**.

## GPT-5.6 Sol and Terra retirement

On December 2, 2026, Codex removed GPT-5.6 Sol and GPT-5.6 Terra from the
model picker for most users. Starting December 23, Codex will automatically
switch models the next time you send a message in an affected thread.

- GPT-5.6 Sol → **GPT-6.2 Sol**
- GPT-5.6 Terra → **GPT-6.1 Terra**

The [Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes) list exceptions for Daybreak Blue and workspaces with UAE inference residency.

## GPT-5.5 retirement

On October 14, 2026, at noon PDT (19:00 UTC), GPT-5.5 retired from
Codex for users signed in with ChatGPT. The OpenAI API and Codex sessions
authenticated with an API key aren't affected.

For Codex with ChatGPT sign-in, choose an available replacement:

- On Plus, Pro, Business, Enterprise, and Edu plans, choose **GPT-6.2 Sol**
  (`gpt-6.2-sol`) when available.
- On Free and Go plans, choose **GPT-6 Luna** (`gpt-6-luna`) in the desktop app
  when available.

Replace `gpt-5.5` in workspace defaults, saved model settings, managed
configurations, custom agents, scheduled tasks, and scripts that select a model.

See [workspace model availability](./enterprise/workspace-model-availability.md#prepare-for-the-gpt-55-retirement)
for administrator guidance.

<a id="app-other-models"></a>
<a id="cli-other-models"></a>
<a id="ide-other-models"></a>

## Other models

With API-key authentication, model availability follows your API organization
and project. GPT-5.5 remains available through the OpenAI API and in Codex
sessions authenticated with an API key. See the [API model catalog](https://developers.openai.com/api/docs/models).

For a custom model provider or gateway, use a compatible Responses API endpoint.
See [Custom model providers](./config-file/config-advanced.md#custom-model-providers)
for configuration and [Gateway compatibility](./enterprise/gateway-compatibility.md)
for streaming, tool, and conversation requirements. Current Codex releases don't
support `wire_api = "chat"` or a Chat Completions-only endpoint.

<a id="app-deprecated-codex-models"></a>
<a id="cli-deprecated-codex-models"></a>
<a id="ide-deprecated-codex-models"></a>

## Deprecated Codex models

GPT-5.3-Codex-Spark retired on September 14, 2026, and is no longer available
in the ChatGPT desktop app, Codex CLI, or IDE extension. Update saved
configurations, custom agents, and scripts that select `gpt-5.3-codex-spark`
to use an [available model](./models.md#recommended-models). See the
[Spark retirement notice](https://learn.chatgpt.com/docs/changelog#codex-2026-09-14-codex-spark-deprecation).

GPT-5.5 retired from Codex with ChatGPT sign-in on October 14, 2026, at noon
PDT (19:00 UTC). Replace `gpt-5.5` with a model available to your account and
client. API-key sessions aren't affected. See
[GPT-5.5 retirement](./models.md#gpt-55-retirement) for plan-specific
replacements and the migration checklist.

The `gpt-5.4` and `gpt-5.4-mini` models retired from Codex with ChatGPT sign-in
on August 31, 2026. Replace `gpt-5.4` with `gpt-6-sol` and
`gpt-5.4-mini` with `gpt-6-luna` when available to your plan and client.
In Enterprise and Edu, an administrator must enable Luna first. Update workspace
defaults, saved model settings, managed configurations, custom agents, and
scheduled tasks with an available replacement.

The `gpt-5.2` and `gpt-5.3-codex` models are already deprecated in Codex when
you sign in with ChatGPT. Update scripts, configuration files, and
`codex exec --model` commands that still reference those models.

The OpenAI API and Codex authenticated with your own API key aren't affected
by the GPT-5.4 retirement. For current API model availability, see the
[API models page](https://developers.openai.com/api/docs/models).

<a id="app-configure-your-default-local-model"></a>
<a id="cli-configure-your-default-local-model"></a>
<a id="ide-configure-your-default-local-model"></a>

## Configure your default local model

The ChatGPT desktop app, Codex CLI, and IDE extension use the same `config.toml`
[configuration file](./config-file/config-basic.md). To specify a model, add a
`model` entry to your configuration file. If you don't specify a model, the
ChatGPT desktop app, Codex CLI, or IDE extension uses a recommended model.
This example selects GPT-6.2 Sol in the app or CLI. If you share the file with
the IDE extension, choose a model available in every client you use.

```toml
model = "gpt-6.2-sol"
```