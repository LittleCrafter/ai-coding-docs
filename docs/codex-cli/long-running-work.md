# Long-running work

> For the complete documentation index, see [llms.txt](https://learn.chatgpt.com/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

**Surface: Desktop app**

<a id="app-use-persistent-mode"></a>

## Use Persistent mode

**Persistent mode** lets Codex keep working toward your goal over time. When Codex sees an opportunity to improve its work, it can continue iterating without waiting for another prompt.

**Persistent mode can use substantially more tokens on some tasks.** You may reach your [usage limits](./pricing.md) sooner.

<a id="app-get-started"></a>

### Get started

Persistent mode is off by default. In the ChatGPT desktop app, go to **Settings > General** and turn on **Persistent mode**. This adds the infinity button (∞) to the model picker.

1. Return to your chat, open the model picker below the prompt, and select **GPT-6.3 Astra**.
2. Select the infinity button next to the reasoning slider. The picker shows **Persistent**. Reasoning effort is fixed while Persistent mode is active.
3. Describe what you want Codex to accomplish and then send your prompt.

> Illustration: Select the infinity button beside the reasoning slider to turn on Persistent mode for GPT-6.3 Astra.

<a id="app-long-running-tasks"></a>

### Long-running tasks

Use Persistent mode when you want Codex to work through several stages of a task without waiting for you to start each one.

You can ask Codex to rebuild a React Native app as two native apps, one in Kotlin for Android and one in Swift for iOS. Codex can use the existing app as a reference and work through the migration feature by feature.

<a id="app-persistent-vs-goal"></a>

#### `/persistent` vs `/goal`

The original `/goal` workflow relied on reminders between turns to resume unfinished work. In Persistent mode, Codex can act on feedback about one feature and continue with the rest of the migration in the same turn.

On supported models, `/persistent` and `/goal` both turn on Persistent mode. You can keep typing `/goal` followed by your request. There’s no separate goal to manage.

Your usual [permissions and approvals](./sandboxing.md) still apply.

<a id="app-wait-for-new-input"></a>

### Wait for new input

Persistent mode can keep a task open while Codex waits for new input. Tell Codex what to check, what to do when something changes, and when to stop.

When the app shows **Resting**, Codex is waiting between checks and uses no model tokens. It resumes on its own and uses tokens to check for changes and act on them.

For example, while you review a [page in ChatGPT Space](./space/pages.md#comment-and-collaborate), Codex can check for new comments, make the edits you request, and reply in each thread. Between comments, it waits for your next revision without a new prompt in chat.

> Illustration: A reviewer asks which export formats are available. Codex names CSV and JSON in the draft and replies in the comment thread.

<a id="app-iterate-on-visual-work"></a>

### Iterate on visual work

For a 3D scene, you can specify what the viewer should see and leave creative decisions to Codex. Changing the camera angle might reveal an area that needs more detail. Codex can inspect the render, adjust the geometry or lighting, and render the scene again to see how the changes work together.

These clips show two results from the same request to animate a proof about the Navier–Stokes equations. Codex spent about 25 minutes in Persistent mode (left) and 7 minutes in Ultra mode (right).

> Illustration: Two animations of the same proof, with Persistent mode on the left and Ultra mode on the right.

<a id="app-steer-codex-while-it-works"></a>

### Steer Codex while it works

Persistent mode helps Codex stay focused on your original goal through extended conversations. As you [steer Codex](./prompting.md#steering-and-queuing), it can incorporate your feedback and return to unfinished work within the same turn.

If you ask Codex what caused a bug while it’s fixing it, Codex can explain what it found and continue working on the fix without waiting for another prompt.

For work that may take many steps, give ChatGPT a clear outcome, constraints,
and definition of done. Keep related work in the same chat so
ChatGPT can use the same context to choose the next step and decide when the
work is complete.

**Surface: Web**

For a long-running task in ChatGPT on the web, consider a higher reasoning setting. Include the outcome,
constraints, and review criteria in your prompt.

Continue in the same web chat to add context, change constraints, or
ask for a status update. Use separate chats when independent tasks can run in
parallel, and avoid giving two tasks write access to the same connected source.
For related work, keep the chats and source files together in a
[project](./projects.md).

**Surface: CLI**

In an interactive Codex CLI session, enter `/goal` to start Goal mode. Continue
the same session to steer the work or ask for a status update.

**Surface: IDE extension**

In the IDE extension chat, enter `/goal` to start Goal mode for the open
workspace. Continue the same chat to steer the task while it runs.

**Surface: Desktop app**

<a id="app-use-goal-mode-on-other-models"></a>

## Use Goal mode on other models

If Persistent mode isn't available, enter `/goal` to start Goal mode. The
progress row lets you pause, resume, edit, or clear the goal while ChatGPT works.

> Illustration: ChatGPT desktop app goal progress controls above the composer

<a id="start-a-goal"></a>
<a id="define-what-done-means"></a>
<a id="steer-a-running-goal"></a>
<a id="run-goals-in-parallel"></a>
<a id="related-docs"></a>

<a id="app-start-a-goal"></a>
<a id="cli-start-a-goal"></a>
<a id="ide-start-a-goal"></a>

## Start a goal

Type `/goal` in the ChatGPT desktop app, Codex CLI, or the IDE extension. The
goal text becomes both the first prompt and the completion criteria for the
task.

If the outcome is still unclear, start with `/plan`. Ask ChatGPT to interview you,
identify constraints, and turn the result into a goal with measurable success
criteria. Then start the refined goal with `/goal`.

<a id="app-define-what-done-means"></a>
<a id="web-define-what-done-means"></a>
<a id="cli-define-what-done-means"></a>
<a id="ide-define-what-done-means"></a>

## Define what done means

Write a goal that lets ChatGPT verify its own progress. Include three things when
they apply:

| Goal element     | What to include                                                               |
| ---------------- | ----------------------------------------------------------------------------- |
| **Outcome**      | Describe the result you want, not only the activity ChatGPT should perform.   |
| **Constraints**  | Name required tools, boundaries, compatibility needs, or approaches to avoid. |
| **Verification** | Add tests, measurements, or review criteria that prove the work is complete.  |

For example:

```text
Migrate this codebase from JavaScript to TypeScript. Preserve existing behavior,
compile in strict mode without explicit `any` types, and make the full test suite pass.
```

**Surface: Desktop app**

<a id="app-steer-a-running-goal"></a>

## Steer a running goal

In Goal mode, use the progress row above the composer to pause or resume work,
edit the goal, or clear it. You can also send follow-up messages while the goal
runs to add context or adjust constraints.

Use a side chat when you want a status recap or an explanation without
interrupting the main chat. Pause the goal before you expect to lose
connectivity, then resume it when you're ready for ChatGPT to continue.

**Surface: Web**

<a id="steer-a-running-task"></a>

<a id="web-steer-running-work"></a>

## Steer running work

Continue in the same chat to add context, adjust constraints, or ask
for a status recap. Start a separate chat when another task can run
independently.

**Surface: CLI**

<a id="cli-steer-a-running-goal"></a>

## Steer a running goal

Send a follow-up message in the same interactive session to add context or
adjust constraints. Ask for a status recap when you want Codex to summarize
progress before it continues.

**Surface: IDE extension**

<a id="ide-steer-a-running-goal"></a>

## Steer a running goal

Continue in the same IDE chat to add context, adjust constraints, or ask for a
status recap. Keep the workspace available while the goal is running.

Starting a goal doesn't grant ChatGPT broader access. It keeps the same
[sandbox and approval policy](./sandboxing.md) and pauses when it
needs a decision. With [automatic approval
reviews](./sandboxing/auto-review.md), a separate reviewer can
evaluate eligible requests without expanding those boundaries.

<a id="app-run-goals-in-parallel"></a>
<a id="cli-run-goals-in-parallel"></a>
<a id="ide-run-goals-in-parallel"></a>

## Run goals in parallel

Each chat keeps its own context, messages, results, and goal. Run chats
concurrently, but avoid letting two chats change the same files. Use
[worktrees](./environments/git-worktrees.md) to give parallel coding chats separate
checkouts.

**Surface: Desktop app**

For local work, turn on **Prevent sleep while running** in settings so your Mac
stays awake. Use [Pets](./pets.md) or [system
notifications](./notifications.md) to see when a chat needs input
or is ready for review.

<a id="app-related-docs"></a>
<a id="cli-related-docs"></a>
<a id="ide-related-docs"></a>

## Related docs

- [Projects and chats](./projects.md)
- [Goal mode and prompting](./prompting.md#goal-mode)
- [Git worktrees](./environments/git-worktrees.md)

**Surface: Web**

<a id="web-related-docs"></a>

## Related docs

- [Projects and chats](./projects.md)
- [Scheduled tasks](./automations.md)
- [Sandbox and permissions](./sandboxing.md)