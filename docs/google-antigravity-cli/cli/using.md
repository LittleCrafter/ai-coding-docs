# CLI setup and quick tips

Configure Antigravity CLI preferences and use everyday TUI shortcuts without leaving your terminal.

## Settings

Antigravity CLI stores preferences in a JSON configuration file and exposes an interactive settings menu inside the TUI:

*   **Configuration file**: Edit `~/.gemini/antigravity-cli/settings.json` directly (full key reference in **[CLI settings](https://antigravity.google/docs/settings?tab=cli)** and **[CLI reference](./reference.md#configuration-keys-settingsjson)**).
*   **Settings panel**: Type `/config` or `/settings` in the prompt box to open the full-screen overlay menu, change an option, and save it immediately to disk.
*   **Command-line overrides**: Flags such as `--sandbox`, `--mode`, or `--dangerously-skip-permissions` override saved settings for the current session without modifying `settings.json`. The settings panel highlights active flag overrides.

## Quick tips

The following table summarizes common everyday commands and shortcuts:

| Action or feature | Tip or command |
| --- | --- |
| **Auto-complete file paths** | `@` triggers path suggestions |
| **Clear prompt or open transcript** | Press Esc twice to clear your prompt box (when no streaming is active). On an empty prompt while the agent is idle, this opens [transcript mode](./conversations.md#browsing-and-rewinding-with-transcript-mode) in full-screen mode, or the chat-only rewind picker in inline mode |
| **Terminal commands** | Use `!` at the start of your prompt to run terminal commands directly |
| **Help** | Type `?` in an empty prompt box to list active keyboard shortcuts and slash commands |
| **Reduce noise from tool calls** | Set `verbosity` to **low** in `/config` to minimize outputs from tool calls |
| **Manage permissions** | Control permissions using `/config` or [`/permissions`](./commands/permissions.md) |
| **Go back in conversation** | Use `/rewind` or `/undo` to rewind conversation history and files, or press Esc twice on an empty prompt to rewind only the conversation |
| **Fork conversation** | Use [`/fork`](https://antigravity.google/docs/fork?tab=cli) to branch the conversation at the current point while keeping the existing workspace |
| **Clear conversation** | Use `/clear` to clear the prompt and start a new conversation session |
| **Resume conversation** | Use [`/resume`](./commands/resume.md) to list and resume previous conversation logs |
| **Monitor parallel sessions** | Run `agy agentview` to open [Agent View](./agent-view.md) and triage, search, and approve conversations side by side (`v1.6.0+`) |
| **Open the browser workspace** | Run `agy --hub` to launch the [Browser web UI (`--hub`)](./hub.md) on `localhost:4400` (`v1.6.0+`) |
| **Detach from shared server** | Run `/detach` when attached to the [shared local CLI server](./agent-view.md#shared-local-cli-server) to leave active turns running in the background (`v1.6.0+`) |
| **Auto-save resume** | When you close the CLI, it prints the exact command needed to resume that session |

## Keybindings

Antigravity CLI supports custom keybindings through `/keybindings` or `~/.gemini/antigravity-cli/keybindings.json`. To reset to defaults, delete `keybindings.json` (note that `cli.exit`, `cli.escape`, and `cli.enter` can’t be disabled).

*   **[CLI reference (default keybindings)](./reference.md#default-keybindings)**: Complete table of default TUI shortcuts, action IDs, flags, and `settings.json` keys.
*   **[Command cheat sheet](https://antigravity.google/docs/cheatsheet?tab=cli)**: Printable one-page CLI shortcut and launch-command card.
*   **[Keybindings configuration](https://antigravity.google/docs/settings?tab=cli#keybindings-configuration)**: JSON schema and remapping examples for `~/.gemini/antigravity-cli/keybindings.json`.

## Next steps

*   **[CLI settings](https://antigravity.google/docs/settings?tab=cli)**: Configure rendering modes, safety presets, status lines, and `settings.json` objects.
*   **[CLI reference](./reference.md)**: Look up every CLI slash command, flag, subcommand, and environment variable.
*   **[CLI troubleshooting](./troubleshooting.md)**: Resolve PATH, keyring, SSH clipboard, and updater issues.