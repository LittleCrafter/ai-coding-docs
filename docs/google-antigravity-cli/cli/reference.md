# CLI commands

Available on: Antigravity CLI

Look up Antigravity CLI interactive slash commands, keyboard shortcuts, startup flags, shell subcommands, update commands, `settings.json` keys, and environment variables. Type `/` inside the prompt box for interactive autocomplete, or run `agy help` from your terminal.

*   **[Core slash commands](#core-slash-commands)**: Interactive `/` commands inside the CLI prompt box.
*   **[Default keybindings](#default-keybindings)**: Global, prompt-editing, navigation, and tool-confirmation shortcuts.
*   **[Command-line flags](#command-line-flags)**: Startup flags for `agy`, including execution modes, headless mode, and sandboxing.
*   **[Updating the CLI](#updating-the-cli)**: Upgrade `agy` with `agy update`, check versions, and run shell subcommands.
*   **[Configuration keys (`settings.json`)](#configuration-keys-settingsjson)**: All `~/.gemini/antigravity-cli/settings.json` keys, defaults, and environment variables.

## Core slash commands

Type `/` inside the prompt box to open the typeahead command menu. Everyday commands appear first, followed by grouped sections for workspace tools, multi-agent reasoning, and account or appearance commands.

| Command | Category | Alias | Purpose |
| --- | --- | --- | --- |
| **[`/btw`](https://antigravity.google/docs/commands/btw) `<query>`** | Utilities | — | Ask a [side question in the background](https://antigravity.google/docs/commands/btw) without interrupting the main conversation. |
| **`/clear`** | Utilities | `/new` | Clear the terminal and reset active conversation contexts. |
| **[`/compact`](https://antigravity.google/docs/commands/compact) `[message]`** | Conversations | — | Summarize the conversation into a [compaction checkpoint](https://antigravity.google/docs/commands/compact) to free context, and optionally continue with `<message>`. |
| **`/config`** | Configurations | `/settings` | Open the interactive Settings Editor overlay. |
| **[`/diff`](./commands/diff.md)** | Utilities | — | Open the [interactive diff viewer](./commands/diff.md) to inspect changes, turns, and commits. |
| **[`/effort`](./commands/effort.md) `[level]`** | Configurations | — | Set or inspect the active model’s [reasoning effort level](./commands/effort.md) (`low` through `max`, depending on the model). |
| **`/exit`** | Core | `/quit` | Close the TUI session and restore your host shell. |
| **[`/fork`](https://antigravity.google/docs/fork?tab=cli)** `[project_id]` | Conversations | `/branch` | [Branch the active conversation](https://antigravity.google/docs/fork?tab=cli) into a parallel session, optionally in another project. |
| **`/help`** | Utilities | — | Open the help panel showing commands and shortcuts. |
| **`/mcp`** | Tools and tasks | — | Open the Model Context Protocol (MCP) server manager. |
| **`/model`** | Configurations | — | Choose your preferred reasoning model (persists across sessions). Use `/model <model> <prompt>` to run one prompt on another model without changing your default. |
| **[`/permissions`](./commands/permissions.md)** | Configurations | — | Open the interactive tool permissions manager panel. |
| **[`/plan`](https://antigravity.google/docs/plan)** `[task]` | Planning | — | Explore the codebase, clarify requirements, and draft a reviewable [Implementation Plan](https://antigravity.google/docs/implementation-plan). |
| **[`/plugin`](https://antigravity.google/docs/plugins?tab=cli)** | Tools and tasks | `/plugins` | Open the interactive [Plugins Manager](https://antigravity.google/docs/marketplace?tab=cli) or run inline `install`, `uninstall`, `enable`, `disable`, and `list` commands. |
| **[`/resume`](./commands/resume.md)** | Conversations | `/switch`, `/conversation` | Open the [conversation picker overlay](./commands/resume.md) to select and load previous threads. |
| **`/rewind`** | Conversations | `/undo` | Roll back conversation history to a previous message. |

### Tools, workspace, and automation slash commands

| Command | Category | Alias | Purpose |
| --- | --- | --- | --- |
| **`/add-dir <path>`** | Utilities | — | Add a directory path to the active workspace. |
| **[`/agents`](./commands/agents.md)** | Tools and tasks | — | Open the [Agent Manager panel](./commands/agents.md) to switch custom agents and monitor background subagents. |
| **[`/agy-customizations`](https://antigravity.google/docs/commands/agy-customizations)** `[request]` | Tools and tasks | — | Load the [customization reference](https://antigravity.google/docs/commands/agy-customizations) so the agent can create, fix, or explain rules, skills, plugins, hooks, and MCP servers. |
| **`/artifact`** | Tools and tasks | — | Open the Artifact Review panel. |
| **[`/browser`](https://antigravity.google/docs/commands/browser)** `<task>` | Tools and tasks | — | Delegate web browsing, UI verification, and in-browser debugging to the [browser subagent](https://antigravity.google/docs/commands/browser). |
| **[`/detach`](./agent-view.md#detach-and-reattach)** | Core | — | Detach from the [shared local CLI server](./agent-view.md#shared-local-cli-server), leaving active sessions running in the background. |
| **`/hooks`** | Tools and tasks | — | Browse active pre-flight and post-format script hooks. |
| **[`/learn`](https://antigravity.google/docs/commands/learn)** `[instruction]` | Tools and tasks | — | Capture session corrections as persistent [rules or skills](https://antigravity.google/docs/commands/learn) through a reviewable proposal. |
| **`/open <path>`** | Utilities | — | Open the specified path in your default system editor. |
| **[`/schedule`](https://antigravity.google/docs/commands/schedule)** `<when> <task>` | Tools and tasks | — | Set a [one-shot timer or recurring cron schedule](https://antigravity.google/docs/commands/schedule) that wakes the agent with an instruction. |
| **`/skills`** | Tools and tasks | — | Browse loaded local and global Agent Skills. Run `/skills reload` to reload skills from disk. |
| **`/tasks`** | Tools and tasks | — | Open the Task Manager panel to monitor background shell execution logs. |

### Multi-agent reasoning and remote workflow slash commands

| Command | Category | Alias | Purpose |
| --- | --- | --- | --- |
| **[`/boost`](https://antigravity.google/docs/boost)** `<task>` | Reasoning | — | Run on-demand multi-agent deep reasoning loops. |
| **`/credentials [list|delete <credential-id>]`** | Account | `/creds` | Manage cloud credentials and secrets in [Remote Agents](https://antigravity.google/docs/remote-agents?tab=cli) sessions. Run without arguments to add or rotate secrets with masked input. |
| **[`/goal`](https://antigravity.google/docs/commands/goal)** `<objective>` | Reasoning | — | Run autonomously until the [goal is verified complete](https://antigravity.google/docs/commands/goal), without intermediate pauses. |
| **[`/grill-me`](https://antigravity.google/docs/commands/grill-me)** `[task]` | Planning | — | Have the agent [interview you](https://antigravity.google/docs/commands/grill-me) one question at a time, with a recommended answer for each, before it starts work. |
| **`/projects`** | Conversations | — | Create and edit local projects, or cloud projects during [Remote Agents](https://antigravity.google/docs/remote-agents?tab=cli) sessions. |
| **[`/remote-control`](https://antigravity.google/docs/remote-control?tab=cli#interactive-mode) `[on/off]`** | Utilities | — | Toggle Remote Control for the active terminal session. |
| **[`/swarm`](https://antigravity.google/docs/swarm)** `<task>` | Reasoning | — | Run a [swarm](https://antigravity.google/docs/swarm) of named workers and a verifier that coordinate on a shared message board. |
| **[`/swarm board`](https://antigravity.google/docs/swarm#live-board)** | Reasoning | — | Open the [live swarm board](https://antigravity.google/docs/swarm#live-board) full screen (Alt + S). |
| **[`/teamwork`](https://antigravity.google/docs/teamwork)** `<task>` | Reasoning | — | Launch [collaborative multi-agent teams](https://antigravity.google/docs/teamwork) for long-horizon projects (paid plans). |

### Account, appearance, voice, and utility slash commands

| Command | Category | Alias | Purpose |
| --- | --- | --- | --- |
| **[`/antigravity-guide`](https://antigravity.google/docs/commands/antigravity-guide)** `[question]` | Utilities | — | Ask how to use or configure Antigravity and get an answer from the [official documentation](https://antigravity.google/docs). |
| **[`/changelog`](./commands/changelog.md)** | Utilities | — | Open the [interactive release notes viewer](./commands/changelog.md) or print CLI changes in headless mode. |
| **[`/context`](./commands/context.md)** | Utilities | — | Open the [context usage visualization panel](./commands/context.md). |
| **`/copy [n|btw]`** | Utilities | — | Copy the last agent response, the n-th most recent response, or the latest [`/btw`](https://antigravity.google/docs/commands/btw) answer. |
| **[`/credits`](./commands/credits.md)** | Account | — | View remaining AI credits and purchase links. |
| **`/feedback`** | Utilities | — | Open the feedback submission panel. |
| **`/keybindings`** | Configurations | — | Open the interactive Keyboard Shortcut Editor. |
| **`/logout`** | Account | — | Disconnect your profile and purge authentication tokens from the secure keyring. |
| **`/migrate-agent-settings`** | Configurations | — | Discover and migrate MCP servers, skills, slash commands, subagents, and instruction files from Claude Code, Codex, Cursor, and Gemini CLI into one Antigravity plugin. |
| **`/rename <name>`** | Conversations | — | Rename the active session thread. |
| **[`/statusline`](./commands/statusline.md)** | Configurations | — | Open the Status Bar customization overlay. |
| **[`/theme`](https://antigravity.google/docs/themes?tab=cli)** `[scheme]` | Configurations | — | Open the interactive **Color Scheme** picker, switch to a named scheme, or run `import`, `new`, and `delete` for [custom color themes](https://antigravity.google/docs/themes?tab=cli). |
| **`/thinking [on|off]`** | Configurations | — | Toggle streaming the model’s full thinking in the transcript while it thinks and keeping it expanded when done (saved as `showThinking` in `settings.json`). |
| **[`/title`](./commands/title.md) `[on/off]`** | Configurations | — | Toggle or set terminal window title updates. |
| **[`/usage`](./commands/usage.md)** | Utilities | `/quota` | Display model quota usage. |
| **[`/voice`](./commands/voice.md)** | Utilities | — | Talk with the agent by voice (`/voice live`) or dictate a prompt (`/voice dictate`). `/record` always dictates. |

## Default keybindings

Customize these shortcuts interactively with `/keybindings`. On macOS, Ctrl shortcuts stay Ctrl, and Alt shortcuts map to Option automatically without changing terminal Option-as-Meta settings (set `AGY_CLI_MAC_OPTION_AS_ALT=0` to disable).

### Global controls

Active regardless of which panel, overlay, or prompt has focus.

| Key | TUI command | Action behavior |
| --- | --- | --- |
| Esc | `cli.escape` | Closes active panels, halts active streams, or clears empty prompts. |
| Esc twice | `cli.escape` | On an empty prompt while the agent is idle, opens [transcript mode](./conversations.md#browsing-and-rewinding-with-transcript-mode) in full-screen mode, or the chat-only rewind picker in inline mode. |
| Ctrl + C | `cli.escape` | Interrupts the agent’s active turn. When nothing is running, press twice to exit the CLI. |
| Ctrl + D | `cli.exit` | Exits the CLI session (only when the prompt box is empty). |
| Ctrl + Z | `cli.suspend` | Suspends the CLI session to the terminal background. |
| Ctrl + L | `cli.clear_screen` | Refreshes and clears the visual terminal buffer. |
| Alt + \[ | `agent_view.focus_left` | Opens [Agent View](./agent-view.md) or steps one layout left toward the list-only view. See [Agent View keyboard shortcuts](./agent-view.md#keyboard-shortcuts) for list actions. |
| Alt + \] | `agent_view.focus_right` | Steps one [Agent View](./agent-view.md) layout right toward the single-conversation view. |

### Prompt focus keys

Active while typing in the prompt box.

| Key | TUI command | Action behavior |
| --- | --- | --- |
| Enter | `cli.enter` | Submits your prompt or active menu selection to the agent. |
| Alt + M | `prompt.submit_alternate` | Sends one message opposite to your **Queued Messages** setting: after the active step instead of waiting for turn end, or queued instead of mid-turn. |
| Alt + Enter / Ctrl + J / Shift + Enter | `prompt.insert_newline` | Inserts a newline without submitting. |
| Shift + Tab | `cli.cycle_mode` | Cycles between execution modes (`default` > `accept-edits` > `auto` > `plan`; `auto` only where available). |
| Ctrl + V / Alt + V | `edit.paste` | Pastes text, image files, or clipboard blocks into the prompt. |
| Ctrl + O | `view.toggle_trajectory` | Expands or collapses detailed tool reasoning outputs. |
| Ctrl + R | `view.review_artifact` | Opens the Artifact Review panel. |
| Ctrl + G | `edit.open_editor` | Opens your prompt in your external editor (the `editor` setting; defaults to `$EDITOR`). |
| Alt + J | `subagent.jump_to_waiting` | Switches focus to the next subagent awaiting confirmation. |
| Ctrl + K | `subagent.approve_fast` | Approves the pending subagent action shown in the status alert. |
| Alt + S | `swarm.board` | Opens the [live swarm board](https://antigravity.google/docs/swarm#live-board) full screen. |
| Alt + X | `swarm.dismiss` | Dismisses a finished swarm’s [status row](https://antigravity.google/docs/swarm#live-status-line). |
| Ctrl + A | `—` | Moves the insertion cursor to the start of the line. |
| Ctrl + E | `—` | Moves the insertion cursor to the end of the line. |
| Ctrl + \_ / Ctrl + Shift + \- | `edit.undo` | Reverts the last edit. |
| Ctrl + Shift + Z | `edit.redo` | Redoes the last undone edit. |
| Ctrl + Y | `edit.yank` | Pastes (yanks) text from the kill ring. |
| Ctrl + D | `—` | Forward delete (only when the prompt box isn’t empty). |
| F5 | `voice.start_dictation` | Starts or stops [voice dictation](./commands/voice.md). |
| F6 | `live.toggle` | Starts a live voice call, or toggles mute during an active call. |
| Shift + F6 | `live.mute` | Mutes or unmutes an active live voice call. |
| F7 | `live.stop` | Ends an active live voice call. |

### Navigation and scrolling

Active inside selection panels, menus, and scrollable text views.

| Key | TUI command | Action behavior |
| --- | --- | --- |
| ↑ / ↓ | `navigation.up` / `navigation.down` | Moves highlighted selection up or down by one item. |
| PgUp / Shift + ↑ | `navigation.page_up` / `navigation.half_page_up` | PgUp scrolls up one page; Shift + ↑ scrolls up half a page. |
| PgDn / Shift + ↓ | `navigation.page_down` / `navigation.half_page_down` | PgDn scrolls down one page; Shift + ↓ scrolls down half a page. |
| Ctrl + Home / Ctrl + End | `navigation.go_to_top` / `navigation.go_to_bottom` | Jumps the active viewport to the top or bottom. |
| ← / → | `navigation.left` / `navigation.right` | Switches pages inside multipage panels (such as the Session Picker). |
| Tab | `navigation.tab` | Confirms the highlighted slash-command autofill option. |
| F2 | `item.rename` | Renames the highlighted conversation in the conversation picker. |
| F4 | `item.delete` | Deletes the highlighted conversation in the conversation picker. |

### Tool confirmations

Active during tool and artifact approval prompts.

| Key | TUI command | Action behavior |
| --- | --- | --- |
| y | `confirm.yes` | Authorizes the proposed tool, command, or active artifact. |
| n | `confirm.no` | Rejects the proposed tool, command, or active artifact. |
| Ctrl + G | `—` | Expands a pending shell command into a full-screen editor inside the CLI so you can edit it before approving (fixed shortcut; doesn’t open your external editor). |
| Shift + A | `—` | Inside the Review panel, approves all generated artifacts in one action (built-in shortcut). |

## Command-line flags

Pass startup flags to `agy` to configure the session, run non-interactively, or connect to local and remote servers.

### Core session and execution flags

| Flag | Default | Description |
| --- | --- | --- |
| **`--mode`** | `""` | Set the agent [execution mode](./modes.md) for this session: `accept-edits`, `auto` (requires the terminal sandbox; not available for business or enterprise accounts; when unavailable, the CLI runs in `default` mode and hides `auto` from Shift + Tab and `/config`), or `plan`. |
| **`--model`** | — | Select the model for this CLI session (list options with `agy models`). |
| **`--effort`** | — | Set the [reasoning effort](./commands/effort.md) for this session (`low` through `max`, depending on the model). |
| **`--agent`** | — | Select the custom agent for this session (list options with `agy agents`). |
| **`--add-dir`** | `[]` | Add a directory to the active workspace (repeatable). |
| **`-c`**, **`--continue`** | `false` | Continue the most recent conversation. |
| **`--conversation`** | — | Resume a previous conversation by ID. |
| **`-i`**, **`--prompt-interactive`** | — | Run an initial prompt interactively and stay in the session. |
| **`--sandbox`** | `false` | Run in a terminal sandbox with OS containment restrictions enabled (no effect if the sandbox isn’t available on your machine). |
| **`--dangerously-skip-permissions`** | `false` | Auto-approve all tool permission requests without prompting. |

### Headless print and structured output flags

| Flag | Default | Description |
| --- | --- | --- |
| **`-p`**, **`--print`**, **`--prompt`** | — | Run a single prompt non-interactively in [headless mode](./headless.md) and print the response. |
| **`--output-format`** | `text` | Output format for print mode (`text`, `json`, or `stream-json`). |
| **`--input-format`** | `text` | Input format for print mode (`text` or `stream-json`). |
| **`--json-schema`** | — | JSON schema string or path to a schema file to enforce structured output in print mode. |
| **`--print-timeout`** | `0s` | Optional time limit for print mode (`0` waits until the turn completes). |
| **`--disable-slash-commands`** | `false` | Disable slash command and skill expansion in print mode. |

### Server, web UI, remote, project, and debug flags

| Flag | Default | Description |
| --- | --- | --- |
| **`--settings`** | `""` | Override `settings.json` keys for this session only (never saved to disk). Pass an inline JSON object starting with `{` or a path to a JSON file. |
| **`--hub`** | `false` | Serve the [Antigravity Web UI](./hub.md) on a local HTTP port instead of launching the terminal UI. |
| **`--hub-port`** | `0` | Port for the local [Web UI](./hub.md) server in `--hub` mode; `0` uses `4400`. |
| **`--remote-control`** | `false` | Create a [Remote Control](https://antigravity.google/docs/remote-control?tab=cli) connection for the CLI session on startup. |
| **`--server`** | `false` | Attach to a running [shared local CLI server](./agent-view.md#shared-local-cli-server), and fail if none is running. Can’t be combined with `--no-server`. |
| **`--no-server`** | `false` | Run with an embedded local server instead of attaching to or starting a [shared local CLI server](./agent-view.md#shared-local-cli-server). Pass before a subcommand, such as `agy --no-server agentview`. |
| **`--remote-agent`** | `false` | Run the session’s conversations on [Remote Agents](https://antigravity.google/docs/remote-agents?tab=cli). With `--project`, opens the remote project with that name or ID; otherwise opens this machine’s default remote project. |
| **`--project`** | — | Project ID or project name for this CLI session. |
| **`--new-project`** | `false` | Create a new project for this session. |
| **`--log-file`** | — | Override the CLI log file path. |

## Updating the CLI

To upgrade Antigravity CLI to the latest version from your shell, run `agy update`:

```bash
# Update Antigravity CLI to the latest version
agy update

# Check your installed version and view the changelog
agy --version
agy changelog
```

If you need to configure shell paths or reinstall the binary, run `agy install` or see [Installation](https://antigravity.google/docs/install?tab=cli).

## Command-line subcommands

Run standalone `agy <subcommand>` commands directly from your shell:

| Subcommand | Description |
| --- | --- |
| **`agy acp`** | Start the [Agent Client Protocol (ACP)](https://antigravity.google/docs/ide/extensions/acp) stdio server so ACP editors can run Antigravity CLI. |
| **`agy agents`** (`agent`) | List available custom agents. |
| **`agy agentview`** | Open the interactive CLI in [Agent View](./agent-view.md). Supports `--needs-you`, `--remote-agent`, and an optional `[search]` query. |
| **`agy changelog`** | Show [changelog and release notes](./commands/changelog.md). |
| **`agy conversations`** | [List, clean, and compact saved conversations](./conversations.md#listing-cleaning-and-compacting-saved-conversations) (`list`, `clean`, and `compact`). |
| **`agy help`** | Show help for subcommands. |
| **`agy install`** | Configure environment paths and shell settings ([Installation](https://antigravity.google/docs/install?tab=cli)). |
| **`agy login`** | Sign in to your account without starting the TUI. Supports `--no-browser` (print the sign-in URL and paste the authorization code) and `--status` (check authentication status and exit `0` if signed in or `1` otherwise). |
| **`agy logout`** | Sign out and clear saved credentials from the keyring. |
| **`agy mcp`** | Manage [MCP servers](https://antigravity.google/docs/mcp?tab=cli) (`add`, `remove`, `list`, `enable`, and `disable`). |
| **`agy mic-serve`** | Serve this machine’s microphone to an Antigravity CLI session on another host. |
| **`agy models`** | List available [models](https://antigravity.google/docs/models). |
| **`agy plugin`** (`plugins`) | Manage [plugins](https://antigravity.google/docs/plugins?tab=cli) (`install`, `uninstall`, `list`, `enable`, and `disable`). |
| **`agy remote-control`** | Manage the [Remote Control](https://antigravity.google/docs/remote-control?tab=cli) background daemon (`start`, `status`, and `stop`). |
| **`agy server`** | Manage the [shared local CLI server](./agent-view.md#shared-local-cli-server) (`start`, `status`, `stop`, `restart`, and `run`). |
| **`agy update`** | Update Antigravity CLI to the latest version. |
| **`agy usage`** | Show your [model quota](./commands/usage.md) without starting the TUI. Add `--json` or `--output-format` (`text`, `json`, or `stream-json`) for scripts. |

## Configuration keys (`settings.json`)

Every key you can set in `~/.gemini/antigravity-cli/settings.json` appears below with its type and default. Any omitted key uses its default. For how the CLI reads and saves the file, and for object-valued settings, see [CLI settings](https://antigravity.google/docs/settings?tab=cli).

### Example `settings.json`

```json
{
    "agentMode": "auto",
    "colorScheme": "tokyo night",
    "altScreenMode": "always",
    "toolPermission": "proceed-in-sandbox",
    "notifications": true,
    "enableTerminalSandbox": true
}
```

To enable editor autocomplete and schema validation (such as in VS Code), add `"$schema": "https://antigravity.google/schemas/v1/settings.json"` at the top of the file. See [Editor autocomplete and validation](https://antigravity.google/docs/settings?tab=cli#editor-autocomplete-and-validation).

### Execution, permissions, and safety

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| **`agentMode`** | string | `"auto"` where available, otherwise `""` (default mode) | Default startup [execution mode](./modes.md): `""` (`default` mode), `"accept-edits"` (auto-approves workspace file edits), `"auto"` (requires the terminal sandbox; auto-approves workspace edits, outside-workspace reads, safe edits in other VCS repositories, and non-replacing additions on safe non-hidden, non-system paths; runs commands in the terminal sandbox by default and auto-checks commands that must run outside it so reversible actions run without prompting while irreversible actions prompt; unavailable for business or enterprise accounts—when unavailable, falls back to `default` and hides `auto` from Shift + Tab and `/config`), or `"plan"` (research and plan before editing). Override per session with `--mode`. |
| **`toolPermission`** | string | `"request-review"` | Global safety preset: `"request-review"` (prompts for write, bash, web, and MCP tools unless allowed), `"proceed-in-sandbox"` (runs sandboxed terminal commands without prompting; matches `"request-review"` if the sandbox isn’t available), `"always-proceed"` (runs commands, web requests, and MCP tools without prompting unless an ask or deny rule matches), or `"strict"` (prompts before every tool action, including file reads, even if an allow rule matches). Deny rules apply in every mode. |
| **`artifactReviewPolicy`** | string | `"asks-for-review"` | Controls whether the agent waits for review when asking for feedback on an artifact such as an implementation plan: `"asks-for-review"` (always waits), `"agent-decides"` (same behavior as `"asks-for-review"`), or `"always-proceed"` (never waits). Doesn’t affect file edits. |
| **`enableTerminalSandbox`** | boolean | `false` | Restricts local commands launched by agents to OS containment rings (no effect if the sandbox isn’t available on your machine). |
| **`allowNonWorkspaceAccess`** | boolean | `false` | Allows reading and editing files outside workspace folders, subject to `toolPermission`, `agentMode`, and permission rules. In `auto` mode, outside-workspace reads, safe edits in other VCS repositories, and non-replacing additions on safe non-hidden, non-system paths are already auto-approved; other outside-workspace writes prompt unless this setting is `true` or a `write_file` allow rule matches. |
| **`trustedWorkspaces`** | string\[\] | `[]` | Folders you chose to trust when prompted. Managed automatically by the CLI. |
| **`model`** | string | `""` | Saved label of the model selected with `/model`. |
| **`modelProvider`** | string | `""` | Set to `"gemini"` to send model requests directly to the Gemini API using `GEMINI_API_KEY` ([Using a Gemini API key](https://antigravity.google/docs/install#using-a-gemini-api-key)). |

### Appearance, layout, and notifications

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| **`colorScheme`** | string | `"terminal"` | Color theme: `"light"`, `"solarized light"`, `"colorblind-friendly light"`, `"dark"`, `"solarized dark"`, `"colorblind-friendly dark"`, `"tokyo night"`, `"terminal"` (inherits native shell colors), `"adaptive"` (switches between `lightColorScheme` and `darkColorScheme` as your terminal background changes), or the name of a [custom color theme](https://antigravity.google/docs/themes?tab=cli) in `~/.gemini/antigravity-cli/themes/`. |
| **`lightColorScheme`** | string | `"light"` | Scheme used by `"adaptive"` on a light terminal background: `"light"`, `"solarized light"`, `"colorblind-friendly light"`, `"terminal"`, or a custom light theme. Ignored by other schemes. |
| **`darkColorScheme`** | string | `"dark"` | Scheme used by `"adaptive"` on a dark terminal background: `"dark"`, `"solarized dark"`, `"colorblind-friendly dark"`, `"tokyo night"`, `"terminal"`, or a custom dark theme. Ignored by other schemes. |
| **`altScreenMode`** | string | `"default"` | Screen buffer usage: `"default"` (renders conversations inline and opens full-screen views in the alternate screen), `"always"` (runs the entire TUI in the alternate screen), or `"never"` (never uses the alternate screen; `settings.json` only). |
| **`verbosity`** | string | `"medium"` | Visual verbosity level: `"high"` (shows every tool call, command, and thought in full), `"medium"` (summarizes related tool calls and thoughts while keeping commands and responses visible), or `"low"` (shows only responses and collapses tool activity into a token summary). |
| **`showThinking`** | boolean | `false` | Streams the model’s full thinking in the transcript while it thinks and keeps it expanded when done. Toggled with `/thinking [on|off]`. |
| **`runningLightSpeed`** | string | `"medium"` | Progress animation speed: `"fast"`, `"medium"`, `"slow"`, or `"off"`. |
| **`usageIndicators`** | string\[\] | `[]` | Opt-in live usage indicators around the prompt (**Usage Indicators** in `/config`; toggle with Space for a live preview): `"context"` (context window usage aligned with the auto-compaction ceiling, such as `ctx 42%`, on the bottom prompt divider), `"quota"` (active model’s remaining quota bar and percentage in the built-in status line), and `"reset"` (time until the active model’s quota resets in the built-in status line). |
| **`hideActiveItems`** | boolean | `false` | Hides the list of active subagents and background tasks below the prompt box (**Show Active Tasks** in `/config`). |
| **`notifications`** | boolean | `false` | Rings the terminal bell and shows a desktop notification when the agent needs approval or an answer, or finishes its turn. |
| **`showTips`** | boolean | `true` | Displays usage tips while the agent generates responses. |
| **`showFeedbackSurvey`** | boolean | `true` | Displays periodic quality feedback surveys after task completions. |

### Editor, input, history, and session behavior

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| **`editor`** | string | `"auto"` | External editor for opening artifacts and files and composing prompts (Ctrl + G): `"auto"` (uses `$EDITOR`, then falls back to `vim`, or `edit` and `notepad` on Windows), `"vim"`, `"emacs"`, or any editor command. |
| **`editorMode`** | string | `"default"` | Prompt editing model: `"default"` (flat editing) or `"vim"` (modal editing). Distinct from `editor`, which sets an external program. See [Vim editor mode](./vim-editor-mode.md). |
| **`vimInsertFirst`** | boolean | `false` | Starts Vim editing in Insert mode and submits on bare Enter. Requires `editorMode` set to `"vim"`. |
| **`copyOnSelect`** | boolean | `true` | In alt-screen mode, copies text to the clipboard when you release a mouse selection. When `false`, the artifact viewer uses your terminal’s native text selection. |
| **`queuedMessages`** | string | `"queue"` | Controls messages sent while the agent is working: `"queue"` (held until the active turn ends) or `"send-immediately"` (delivered after the agent’s active step). |
| **`pickerGrouping`** | string | `"none"` | How [`/resume`](./commands/resume.md) lists conversations: `"none"` (one list, most recent first) or `"grouped"` (grouped by workspace). |
| **`clearScrollbackOnResize`** | boolean | `true` | In inline rendering, clears terminal scrollback when the CLI redraws the conversation (such as after resizing the window). |
| **`disableSlashCommands`** | boolean | `false` | In [headless mode](./headless.md) (`-p`), sends prompts starting with `/` as literal text instead of expanding slash commands or skills. Same as `--disable-slash-commands`. |
| **`historySize`** | integer | `2000` | Prompt history entries kept on disk and trimmed on exit: `-1` keeps every entry; `0` clears history. |
| **`useTerminalCursor`** | boolean | `false` | Uses your terminal’s native cursor shape instead of a block cursor. |
| **`agentViewOnStart`** | boolean | `false` | Opens bare interactive sessions directly in [Agent View](./agent-view.md) on the next launch. Local sessions attach to or start the shared local CLI server unless `--no-server` is passed. Launches with `-c`, `-r`, `--conversation`, `--resume`, `-i`, or `--remote-control` stay in single-conversation view. |
| **`sharedServer`** | string | `"off"` | Default attachment to the [shared local CLI server](./agent-view.md#shared-local-cli-server) for local interactive sessions: `"off"` (stay standalone unless `--server`, `agy agentview`, or `agentViewOnStart` is used), `"attach"` (attach if a server is running, otherwise stay standalone), or `"auto-start"` (attach to a running server or start one in the background). Takes effect on the next launch. |
| **`useG1Credits`** | boolean | `false` | Uses AI credits for model requests after your plan’s quota runs out. Not available for business accounts. |

### Object settings configured in dedicated guides

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| **`permissions`** | object | — | Allow, ask, and deny rules for agent tools. See [`permissions`](https://antigravity.google/docs/settings?tab=cli#permissions). |
| **`statusLine`** | object | — | Custom status line script. See [`statusLine` and `title`](https://antigravity.google/docs/settings?tab=cli#statusline-and-title). |
| **`title`** | object | — | Custom terminal title script. See [`statusLine` and `title`](https://antigravity.google/docs/settings?tab=cli#statusline-and-title). |
| **`sandboxProxy`** | object | — | HTTP proxy for sandboxed terminal commands. See [`sandboxProxy`](https://antigravity.google/docs/settings?tab=cli#sandboxproxy). |
| **`customModelsConfig`** | object | — | Extra models for the Gemini API key setup. See [`customModelsConfig` and `gcp`](https://antigravity.google/docs/settings?tab=cli#custommodelsconfig-and-gcp). |
| **`gcp`** | object | — | Saved by **Use a Google Cloud project** sign-in. See [`customModelsConfig` and `gcp`](https://antigravity.google/docs/settings?tab=cli#custommodelsconfig-and-gcp). |
| **`orchestrator`** | object | — | Model overrides (`planner` and `executor`) for Orchestrator mode. See [`orchestrator`](https://antigravity.google/docs/settings?tab=cli#orchestrator). |
| **`voice`** | object | — | Persistent [`/voice`](./commands/voice.md) preferences (`voiceMode`, `voice`, `fullDuplex`, `volume`, and `playbackSpeed`). Reads the legacy `live` key when `voice` is absent. See [`voice`](https://antigravity.google/docs/settings?tab=cli#voice). |

Note

**Enable Telemetry** in `/config` has no `settings.json` key; the CLI saves that choice with your account.

## Environment variables

Override terminal rendering and macOS shortcut behavior for Antigravity CLI with these environment variables:

| Variable | Values | Description |
| --- | --- | --- |
| **`AGY_CLI_GRAPHICS`** | `kitty`, `iterm2`, `off`, `none`, `false`, `0` | Force an inline terminal graphics protocol or disable inline graphics (replaces `CLI_GRAPHICS`). Inside `tmux` 3.3+, set `AGY_CLI_GRAPHICS=kitty` with `set -g allow-passthrough on` to enable opt-in Kitty graphics passthrough. |
| **`AGY_CLI_OSC94`** | `on`, `off` | Override auto-detection for [OSC 9;4 terminal progress bars](./statusline.md#terminal-progress-bar-osc-94). |
| **`AGY_CLI_MAC_OPTION_AS_ALT`** | `0` | Disables automatic macOS mapping of Option to Alt shortcuts. |

## Next steps

*   **[CLI settings](https://antigravity.google/docs/settings?tab=cli)**: Use the interactive `/config` panel, choose a rendering mode, and see how `settings.json` loads and saves.
*   **[Permissions and sandbox](https://antigravity.google/docs/sandbox?tab=cli)**: Enforce command-line containment and approval rules.
*   **[Plugins and skills](https://antigravity.google/docs/plugins?tab=cli)**: Install plugins or create custom skills and slash commands.
*   **[Installation and auth](https://antigravity.google/docs/install?tab=cli)**: Reinstall Antigravity CLI, configure shell paths, or manage authentication.