# Get started with ChatGPT

> For the complete documentation index, see [llms.txt](https://learn.chatgpt.com/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

## Go from idea to useful result

ChatGPT is an AI agent that you communicate with in natural language:

1. Start with a question, an idea, rough notes, a file, or a task you need to
   complete.

2. Ask ChatGPT to explain information, develop ideas, draft content, research a
   topic, analyze materials, or create something new.

3. Add the context and tools it needs, such as files, web search, projects, or
   plugins.

4. Review the result, correct the direction, and ask for changes. You don't need
   a perfect first prompt or special commands.

## Choose how you want to work

Ask a question and follow up with a task in the same chat. For example,
ask ChatGPT to summarize an interview, then turn the main findings into
a presentation. Review the result and tell ChatGPT what to change.

Use **Instant** for a quick reply. ChatGPT may spend more time reasoning
through a complex request. You can also choose a setting yourself.

- **On the web**, select the model or reasoning control in the message box.
- **On desktop**, select **ChatGPT** and open the control in the message box. Select **Codex** for developer tools such as diffs and code review.
- **On mobile**, tap the message box and open the reasoning control if it appears.

The [models and settings](./models.md) you see depend on your account.
In supported chats, you can change the setting for a follow-up and keep
your earlier messages. Temporary chats and custom GPTs can have different controls.

<a id="what-chatgpt-work-can-do"></a>

### Delegate a task

Describe the result you need and give ChatGPT the files or tools to do the work.
See [Use ChatGPT for work](./use-chatgpt-for-work.md) for example prompts.

> Illustration: ChatGPT comparing vendors and producing a spreadsheet you can review.

Ask it to:

- **Research and analyze information.** Search the web, browse websites,
  compare sources, read files, analyze data, and summarize findings.
- **Use your files and tools.** Bring in uploaded files,
  [projects](./projects.md), memories, ChatGPT Library, and installed
  [plugins](./plugins.md). Plugins can provide connected information, reusable
  workflows, and supported actions.
- **Create finished files.** Draft and refine [documents, presentations,
  spreadsheets, and PDF files](./artifacts-viewer.md). Review the result, ask
  for specific changes, and download the completed file.
- **Create visual and interactive work.** Generate or edit
  [images](./image-generation.md), make interactive
  [visualizations](./visualizations.md), and build or share websites and apps
  with [Sites](./sites.md).
- **Work across websites and apps.** Use the [browser](./browser.md) to
  research and interact with websites. In the desktop app, use the
  [browser extension](./chrome-extension.md),
  [Computer Use](./computer-use.md), and [appshots](./appshots.md) when
  those features are available.
- **Run code and review technical work.** Run code and shell commands, analyze
  data, inspect files, [review code](./code-review.md), and work with
  repositories your selected environment can access.
- **Delegate and continue longer tasks.** Split independent work across
  [subagents](./agent-configuration/subagents.md), follow their progress, and
  keep [long-running work](./long-running-work.md) active.
- **Repeat useful workflows.** Set up [scheduled
  tasks](./automations.md) for recurring work and use
  [skills](./skills-and-plugins.md) to reuse a workflow.
- **Talk through a task.** On supported plans in the desktop app, use
  [ChatGPT Voice](./features/voice.md) to start work, check progress, or
  change direction.

Features depend on your plan, platform, region, rollout, and workspace
  settings. Your workspace administrator can control access to tools for work,
  plugins, browser use, and network access. See [pricing and
  usage](./pricing.md) for how higher reasoning and tools count toward your
  plan.

<a id="choose-cloud-or-local-work"></a>

### Where your task runs

On the web, tasks run in the cloud. You can close the desktop app and
[continue a cloud chat on another device](./use-chatgpt-for-work.md#continue-work-across-devices).

In a managed workspace, your permissions determine where new desktop tasks run.

- **Work Cloud and Work Local.** New tasks run in the cloud automatically.
  To use files or apps on your computer, your admin must also enable
  [Allow local computer access](./enterprise/cloud-local-access.md#how-to-set-up-local-computer-access)
  under **Work Cloud**. Keep your computer online and the desktop app open
  for steps that need it.
- **Work Local only.** Tasks run on your computer. Keep the desktop app open
  while ChatGPT works.

ChatGPT shows its progress and pauses when it needs information or approval.
Review consequential actions before approving them, and check the final result
before you use or share it.

<a id="compare-work-mode-and-codex-on-desktop"></a>

<a id="compare-chatgpt-work-and-codex-on-desktop"></a>

### Compare ChatGPT and Codex on desktop

ChatGPT and Codex have overlapping capabilities. If you
prefer Codex, you can keep using it for research, documents, presentations, and
other knowledge work. When both are available to you, the desktop app changes
the interface and how the agent presents its work.

<details>
<summary>Detailed comparison</summary>

| Difference          | ChatGPT in the desktop app                                    | Codex in the desktop app                               |
| ------------------- | ------------------------------------------------------------- | ------------------------------------------------------ |
| Where to start      | Select **ChatGPT** and choose thinking effort in the composer | Select **Codex** in the product selector               |
| Chats you see       | Open supported conversations from desktop, web, or mobile     | Focus on Codex chats and development projects          |
| Technical detail    | Hide technical details like Git or shell commands             | See developer details, including diff and review views |
| Agent communication | Prefers nontechnical language and finished outputs            | Can include technical and implementation details       |
| Pull requests pane  | Not available in ChatGPT                                      | Available when enabled                                 |

</details>

### Talk to ChatGPT naturally

Write as if you were explaining the request to a helpful colleague. State what
you want to accomplish, add the details that change the answer, and describe the
format you need. Your first prompt is only a starting point—you can add context
or refine the result with follow-up messages.

**Start simple:**

```text
Help me plan a 30-minute team meeting about our new customer feedback process.
```

**Add context:**

```text
Help me plan a 30-minute team meeting about our new customer feedback process. The audience is a customer support team that hasn't seen the process before. Include five minutes for questions and end with clear next steps.
```

**Choose a format:**

```text
Create a 30-minute agenda for a customer support team that hasn't seen our new customer feedback process before. Include five minutes for questions, end with clear next steps, and format it so I can paste it into a calendar invitation.
```

You can continue with simple directions such as:

- “Make this shorter.”
- “Give me three different approaches.”
- “What assumptions are you making?”
- “Ask me questions before you continue.”

Learn more about [prompting](./prompting.md), or take the
[AI Foundations course](https://academy.openai.com/home/courses/ai-foundations-juzjs?utm_source=learn_website)
for guided practice.

## Bring the right context into ChatGPT

Give ChatGPT the information, tools, and instructions that matter to the task.
You don't need to provide everything—include the context that changes what a
good result looks like.

### Keep related work in a project

Projects help you organize ChatGPT around a topic, goal, or ongoing body of
work. Keep related chats, files, and instructions in one project
when the work will continue over time or depend on the same context. [Learn more
about projects.](./projects.md)

### Attach files

You can upload or attach documents, presentations, spreadsheets, PDF files, images,
and data exports. Use them when you want ChatGPT to:

- Summarize or compare them.
- Find patterns or inconsistencies.
- Extract, clean, or reorganize information.
- Use them as source material for a new file.

When ChatGPT creates a file, open the preview and check its contents. You can
then ask for changes without starting over. Learn more about
[working with files](./artifacts-viewer.md).

### Connect tools with plugins

Plugins can connect ChatGPT to the tools and information you use for work, such
as Google Drive, SharePoint, Salesforce, or Gong. Use them when a task depends
on information outside the chat, actions in another system, or a
repeatable workflow.

> Illustration: ChatGPT plugin directory showing connected tools such as Google Drive, Slack, and SharePoint.

Plugin availability depends on your plan, workspace settings, and the plugin
itself. Learn more about [skills and plugins](./skills-and-plugins.md).

## Share a read-only snapshot of a Codex thread

On all Codex plans, you can create a read-only snapshot of a local Codex thread
in the ChatGPT desktop app for macOS. The snapshot doesn't give other people
access to your project or computer.

Before sharing, check who can open the link:

- **Personal account:** Anyone with the link can open the snapshot.
- **Workspace account:** Only authenticated members of the workspace that
  created the snapshot can open it. You can allow everyone in that workspace
  or restrict access to invited people and groups. A workspace administrator
  can turn off workspace share links.

1. Open the thread and select **Share**. You can also use `/share` where slash
   commands are available.
2. For a workspace account, use **Who has access** to choose everyone in your
   workspace or **Only people and groups invited**. For invited-only access,
   add existing workspace members by email or choose workspace groups.
3. Wait for the snapshot to finish uploading, then select **Copy link**.
   Opening the dialog starts the upload, but Codex publishes the snapshot only
   when you select **Copy link**, using your chosen audience and recipients.
4. Open the copied link and review the shared view before sending it to anyone.

A snapshot captures the supported thread content available when you share it.
Later messages and changes don't update the existing snapshot.

Shared snapshots can include user-visible messages, reasoning summaries, image
attachments, images viewed or generated by the agent, and file changes,
including paths and diffs. They don't include the original thread's tool calls,
shell commands, or tool input or output.

Codex redacts known secret patterns before uploading a snapshot. Review the
shared view before sending its link because sensitive content, including file
paths, may remain in messages, images, or diffs.

You can't fork the original thread from a shared snapshot. You can import the
snapshot as an attachment and refer to it in a new thread.

To view or revoke a shared link, open [ChatGPT data
controls](https://chatgpt.com/#settings/DataControls) and select **Shared links**.

## Make the result ready to use

Treat the first result as a draft you can inspect, challenge, and improve. A
polished response can still be incomplete or wrong, so review the details that
matter before you use or share it.

**Check the work:**

- Verify important numbers, names, dates, quotes, and claims.
- Open generated files and inspect every section, tab, slide, or page.
- Confirm that ChatGPT used the correct and most current source material.
- Look for missing information and unsupported assumptions.
- Ask for focused revisions when the result misses the goal.

Then ask ChatGPT to pressure-test the result:

- “What sources did you use for this?”
- “Cite the source for each major claim.”
- “What assumptions did you make?”
- “What information were you unable to access?”
- “What would change your recommendation?”
- “Check this result against the original files.”

If ChatGPT couldn't access a source or complete part of the task, ask it to say
so plainly. An explicit gap is easier to address than a confident guess.

Legal, financial, medical, security, and other high-stakes decisions require
  appropriate expert review. Use ChatGPT to support informed judgment, not
  replace it.

## Next steps

  [Open the quickstart](./quickstart.md)

Start using ChatGPT with a guided first task.

[Learn about prompting](./prompting.md)

Write useful prompts for questions, finished work, and coding tasks.

  [Personalize ChatGPT](./personalize.md)

Set preferences and carry useful context across chats.