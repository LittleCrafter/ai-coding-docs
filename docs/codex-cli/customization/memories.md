# Memories

> For the complete documentation index, see [llms.txt](https://learn.chatgpt.com/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

Memories let ChatGPT and Codex carry useful context from earlier work into
future work.
ChatGPT web uses ChatGPT memory, while local Codex clients use a separate local
memory store and controls.

Keep required team guidance in `AGENTS.md` or checked-in documentation. Treat
memories as a helpful recall layer, not as the only source for rules that must
always apply.

**Surface: Desktop app**

In the ChatGPT desktop app, use `/memories` to choose whether a chat can use
local memories or contribute to future memories. In **Settings >
Personalization**, use **Enable Codex memories** to turn the feature on or off
for the selected machine. Use **Allow memories from tool-assisted chats** to
choose whether chats that use MCP tools or web search can contribute to future
memories.

To reset the selected machine's memory store, select **Delete Codex memories**
and confirm. On the local machine, this also clears Computer History when that
feature is available.

**Surface: Web**

Manage ChatGPT memory from **Settings > Personalization**. On the web, ChatGPT uses
the memory settings available to your account and workspace; it doesn't use a
local Codex memory store or local memory controls.

**Surface: CLI**

In Codex CLI, use `/memories` in an interactive session to control whether the
current chat can use existing local memories or become an input for future
memories. See [Configure local memories](#configure-local-memories) if the
command isn't available.

**Surface: IDE extension**

The IDE extension uses the connected Codex host's local memory store. When
memories are enabled for that host, use the same chat-level controls as Codex
CLI.

**Surface: Desktop app**

[Computer History](./computer-history.md) is a macOS desktop
feature that turns activity across allowed apps and websites into memories and
a timeline that ChatGPT and Codex can reference.

<a id="how-memories-work"></a>
<a id="memory-storage"></a>
<a id="control-memories-per-thread"></a>
<a id="control-memories-per-chat"></a>
<a id="control-memories-per-task"></a>
<a id="review-memories"></a>

<a id="app-how-local-codex-memories-work"></a>
<a id="cli-how-local-codex-memories-work"></a>
<a id="ide-how-local-codex-memories-work"></a>

## How local Codex memories work

After you enable memories, Codex can turn useful context from eligible prior
chats into local memory files. Codex skips active or short-lived sessions,
redacts secrets from generated memory fields, and updates memories in the
background instead of immediately at the end of every chat.

Memories may not update right away when a chat ends. Codex waits until a
chat has been idle long enough to avoid summarizing work that's still in
progress.

Memory generation can also skip a background pass when your Codex rate-limit
remaining percentage is below the configured threshold, so Codex doesn't spend
quota when you're near a limit.

<a id="app-local-memory-storage"></a>
<a id="cli-local-memory-storage"></a>
<a id="ide-local-memory-storage"></a>

## Local memory storage

Codex stores memories under your Codex home directory. By default, that's
`~/.codex`. See [Config and state locations](../config-file/config-advanced.md#config-and-state-locations)
for how Codex uses `CODEX_HOME`.

When you enable memories in a fresh Codex home, the CLI uses
`$CODEX_HOME/memories_v2/` by default. If `$CODEX_HOME/memories/` already
exists, the CLI continues to use that store by default. Set
`memories.version` to choose a version explicitly. With no explicit version,
`memories.dual_write = false` keeps even a fresh profile on v1.

In the desktop app, check both `$CODEX_HOME/memories/` and
`$CODEX_HOME/memories_v2/` for generated summaries and supporting evidence
from prior chats. During the migration, a new local chat with memories enabled
can read from `memories/` and write to both directories, even on a fresh profile.

Treat these files as generated state. You can inspect them when troubleshooting
or before sharing your Codex home directory, but don't rely on editing them by
hand as your primary control surface.

<a id="control-local-memories-per-task"></a>

<a id="app-control-local-memories-per-chat"></a>
<a id="cli-control-local-memories-per-chat"></a>
<a id="ide-control-local-memories-per-chat"></a>

## Control local memories per chat

In the ChatGPT desktop app and Codex TUI, use `/memories` to control memory behavior for
the current chat. Chat-level choices let you decide whether the current
chat can use existing memories and whether Codex can use the chat to
generate future memories.

Chat-level choices don't change your global memory settings.

<a id="app-review-local-memories"></a>
<a id="cli-review-local-memories"></a>
<a id="ide-review-local-memories"></a>

## Review local memories

Don't store secrets in memories. Codex redacts secrets from generated memory
fields, but you should still review memory files before sharing your Codex home
directory or generated memory artifacts.

<a id="enable-memories"></a>
<a id="configuration"></a>

<a id="app-configure-local-memories"></a>
<a id="cli-configure-local-memories"></a>
<a id="ide-configure-local-memories"></a>

## Configure local memories

Local Codex memories are off by default. In the ChatGPT desktop app, open
**Settings > Personalization** and turn on **Enable Codex memories**.

For config-based setup, add the feature flag to `config.toml`:

```toml
[features]
memories = true
```

For config file locations and the full list of memory-related settings, see
[Config basics](../config-file/config-basic.md) and the [configuration
reference](../config-file/config-reference.md).

Common memory-specific settings include:

- `memories.generate_memories`: controls whether newly created chats can be
  stored as memory-generation inputs.
- `memories.use_memories`: controls whether Codex injects existing memories into
  future sessions.
- `memories.disable_on_external_context`: when `true`, keeps chats that used
  external context such as MCP tool calls, web search, or tool search out of
  memory generation. The older `memories.no_memories_if_mcp_or_web_search` key
  is still accepted as an alias.
- `memories.min_rate_limit_remaining_percent`: controls the minimum remaining
  Codex rate-limit percentage required before memory generation starts.
- `memories.extract_model`: overrides the model used for per-chat memory
  extraction.
- `memories.consolidation_model`: overrides the model used for global memory
  consolidation.