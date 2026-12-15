# Pricing

> For the complete documentation index, see [llms.txt](https://learn.chatgpt.com/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

If your Plus, Pro, or Business plan shares an allowance between ChatGPT and
  Codex, text replies on Instant don't count toward it. If ChatGPT switches
  to higher reasoning or generates an image, that step counts even if you
  started on Instant. Check **Settings** > **Usage** for your remaining
  allowance and reset times.

- **Included usage:** Your ChatGPT plan includes a usage allowance. See
  [plan options](#pricing-options) and [included usage](#included-usage).
- **Credits and pay-as-you-go:** Eligible plans can extend usage with credits
  or USD usage-based billing. See [token rates](#token-rates) and
  [speed multipliers](#speed-multipliers).
- **API-key billing:** API-key sessions use separate [API pricing](https://developers.openai.com/api/docs/pricing),
  not your ChatGPT allowance. API prices don't estimate included tasks.

## Pricing options

### Free ($0/month)

Explore Codex capabilities on quick coding tasks.

[Get Free](https://chatgpt.com/plans/free/)

- GPT-6 Luna at Standard speed in the desktop app, subject to rollout
### Go ($8/month)

Use Codex for lightweight coding tasks.

[Get Go](https://chatgpt.com/plans/go)

- GPT-6 Luna at Standard speed in the desktop app, subject to rollout
### Plus ($20/month)

Power a few focused coding sessions each week.

[Get Plus](https://chatgpt.com/explore/plus?utm_internal_source=openai_developers_codex)

- Codex on the web, in the CLI, in the IDE extension, and on iOS
- Cloud-based integrations like automatic code review and Slack
  integration
- [Model options](#feature-availability) include GPT-6.3 Astra,
  GPT-6.2 Sol, and GPT-6 Luna
- Flexibly extend usage with [ChatGPT credits](#credits-overview)
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Plus plan
### Pro ($100/month)

Choose the Pro plan that fits your usage.

[Get Pro](https://chatgpt.com/explore/pro?utm_internal_source=openai_developers_codex)

- Plans at $100, $200, or $500 USD per month
- [Ultrafast](./agent-configuration/speed.md#ultrafast-mode) (on eligible tiers)
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Pro plan
### API Key

Great for automation in shared environments like CI.

[Learn more](./auth.md)

- Codex in the CLI, SDK, or IDE extension
- No cloud-based features (GitHub code review, Slack, etc.)
- Model availability follows the API models available to your key
- Pay for Codex usage based on [API pricing](https://developers.openai.com/api/docs/pricing)

### Business ($20/ user / month*)

Bring Codex into your startup or growing business.

[Get Business](https://chatgpt.com/team-sign-up)

- Access ChatGPT and Codex across desktop and mobile apps
- Larger virtual machines to run cloud chats faster
- Flexibly extend usage with [ChatGPT credits](#credits-overview)
- A secure, dedicated workspace with essential admin controls, SAML SSO,
  and MFA
- No training on your business data by default. [Learn
  more](https://openai.com/business-data/)
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Business plan
### Enterprise & Edu

Unlock Codex for your entire organization with enterprise-grade functionality.

[Contact sales](https://chatgpt.com/contact-sales?utm_internal_source=openai_developers_codex)

- Priority request processing
- Enterprise-level security and controls, including SCIM, EKM, user
  analytics, domain verification, and role-based access control
  ([RBAC](https://help.openai.com/en/articles/11750701-rbac))
- Audit logs and usage monitoring via the [Compliance
  API](https://chatgpt.com/public/admin/api-reference#tag/Codex%20Tasks)
- Data retention and data residency controls
- Other [ChatGPT features](https://chatgpt.com/pricing) as part of the
  Enterprise plan

### API Key

Great for automation in shared environments like CI.

[Learn more](./auth.md)

- Codex in the CLI, SDK, or IDE extension
- No cloud-based features (GitHub code review, Slack, etc.)
- Model availability follows the API models available to your key
- Pay for Codex usage based on [API pricing](https://developers.openai.com/api/docs/pricing)

## Included usage

<a id="what-are-the-usage-limits-for-my-plan"></a>

The number of messages you can send depends on the model used, size and
complexity of your tasks, and whether you run them locally or in the cloud.
Small scripts or routine functions may consume only a fraction of your
allowance, while larger projects, long-running tasks, or extended sessions that
require the agent to hold more context will use significantly more per message.

Tasks that look similar can consume different amounts of your allowance. Model
choice, context, reasoning, tool use, retrieval, and caching all affect usage,
so prompt length alone isn't a reliable estimate.

Compare [GPT-6.3 Astra](./models.md#app-gpt-63-astra) and
[GPT-6.2 Sol](./models.md#app-gpt-62-sol), or see [all models](./models.md).

The estimates below show local messages per five-hour period for Plus and
Standard Business. Pro plans currently have no five-hour limit. Cloud tasks
may use more of your allowance than local messages. Usage depends on the model
and task. These estimates are not fixed message limits; check your
[usage dashboard](#where-can-i-see-my-current-usage-limits) for current limits
and reset times.

| Model | Plus | Standard Business |
| --- | :---: | :---: |
| GPT-6.3 Astra | 18-150 | 18-150 |
| GPT-6.2 Astra | 6-50 | 6-50 |
| GPT-6.2 Sol | 17-180 | 17-180 |
| GPT-6 Astra | 5-45 | 5-45 |
| GPT-6.1 Sol | 15-160 | 15-160 |
| GPT-6.1 Terra | 35-285 | 35-285 |
| GPT-6 Sol | 15-150 | 15-150 |
| GPT-6 Luna | 350-3,000 | 350-3,000 |
| Local messages and cloud chats share your plan's usage allowance. Weekly limits may also apply. |  |  |
| Enterprise/Edu users with flexible pricing have no fixed rate limits. Usage scales with [credits](#credits-overview). |  |  |
| Enterprise and Edu plans without flexible pricing have the same per-seat usage limits as Plus for most features. GPT-6.3 Astra usage limits differ on these plans. |  |  |

Usage limits are shared with other agentic features once pricing for those
features is effective. This currently includes [ChatGPT for
Excel](https://help.openai.com/articles/20001063) on Plus and Pro.

GPT-6.1 Sol usage drawn from your subscription has no long-context surcharge
in Codex or ChatGPT.

## Speed multipliers

Speed multipliers are relative to Standard mode for the same model, where
available. Credits / PAYG means purchased credits and Enterprise pay-as-you-go
usage.

Fast

On ChatGPT Business, Fast uses the Standard rate through December 31, 2026.

| Model                                                                                                                                                           | Included usage | Credits / PAYG |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | -------------- |
| GPT-6.3 Astra                                                                                                                                                   | 2x             | 2x             |
| GPT-6.2 Astra<br />GPT-6.2 Sol                                                    | 2x             | 2x             |
| GPT-6.1 Sol<br />GPT-6.1 Terra                                                    | 2.5x           | 2x             |
| GPT-6 Astra<br />GPT-6 Sol<br />GPT-6 Luna | 2.5x           | 2x             |

Ultrafast

| Model                                                                                                        | Included usage | Credits / PAYG |
| ------------------------------------------------------------------------------------------------------------ | -------------- | -------------- |
| GPT-6.2 Astra<br />GPT-6.2 Sol | 6x             | 3x\* / 6x      |
| GPT-6 Astra                                                                                                  | 8x             | 6x             |
| GPT-6.1 Sol                                                                                                  | 8x             | 6x             |

\* For GPT-6.2 Astra and GPT-6.2 Sol, eligible overages paid with purchased
credits and eligible Enterprise pay-as-you-go usage cost 3x the Standard rate
through February 28, 2027. Both cost 6x starting March 1, 2027 (Pacific time).
Included usage stays at 6x throughout.

Check your [usage dashboard](#where-can-i-see-my-current-usage-limits) for
current limits and reset times. See [Speed](./agent-configuration/speed.md)
for supported models, plan eligibility, and administrator controls.

## Token rates

<a id="what-are-tokens-and-credits"></a>

Tokens are small units of information that ChatGPT reads and writes. Your
prompt, files, chat history, tool results, and ChatGPT's response all
use tokens.

Credits are the unit used to pay for eligible usage on credit-based plans.
After you reach your included limits, available credits let you continue
working. Credit purchase prices and applicable discounts depend on your plan
or agreement.

The rates below are for Standard speed, quoted in credits per million input
tokens, cached input tokens, and output tokens. [Learn more about
tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them).

GPT-6.2 Sol and GPT-6.2 Sol Work have the same token rates at Standard speed.

With GPT-6.3 Astra, audio and video use input tokens. For video, sampled frames
count as image input. Any audio processed counts as 20 input tokens per second.
There’s no separate video fee.

Codex credit billing has no separate cache-write charge. API-key usage follows
[API pricing](https://developers.openai.com/api/docs/pricing).

Check your [usage dashboard](#where-can-i-see-my-current-usage-limits) for your
plan's current limits.

A small subset of Enterprise customers should continue using the legacy rate
card until we migrate you to the new token-based pricing. For more information,
[contact OpenAI
sales](https://chatgpt.com/contact-sales?utm_internal_source=openai_developers_codex).

  <table>
    <thead>
      <tr>
        <th scope="col">Credits per 1M tokens</th>
        <th scope="col" style="text-align:center">
          Input Tokens
        </th>
        <th scope="col" style="text-align:center">
          Cached input tokens
        </th>
        <th scope="col" style="text-align:center">
          Output Tokens
        </th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>GPT-6.3 Astra</td>
        <td style="text-align:center">200 credits</td>
        <td style="text-align:center">10 credits</td>
        <td style="text-align:center">1,000 credits</td>
      </tr>
      <tr>
        <td>GPT-6.2 Astra</td>
        <td style="text-align:center">200 credits</td>
        <td style="text-align:center">10 credits</td>
        <td style="text-align:center">1,000 credits</td>
      </tr>
      <tr>
        <td>GPT-6 Astra</td>
        <td style="text-align:center">250 credits</td>
        <td style="text-align:center">25 credits</td>
        <td style="text-align:center">1,250 credits</td>
      </tr>
      <tr>
        <td>GPT-6.2 Sol</td>
        <td style="text-align:center">50 credits</td>
        <td style="text-align:center">2.5 credits</td>
        <td style="text-align:center">250 credits</td>
      </tr>
      <tr>
        <td>GPT-6.1 Sol</td>
        <td style="text-align:center">50 credits</td>
        <td style="text-align:center">2.5 credits</td>
        <td style="text-align:center">250 credits</td>
      </tr>
      <tr>
        <td>GPT-6.1 Terra</td>
        <td style="text-align:center">25 credits</td>
        <td style="text-align:center">1.25 credits</td>
        <td style="text-align:center">125 credits</td>
      </tr>
      <tr>
        <td>GPT-6 Sol</td>
        <td style="text-align:center">50 credits</td>
        <td style="text-align:center">5 credits</td>
        <td style="text-align:center">250 credits</td>
      </tr>
      <tr>
        <td>GPT-6 Luna</td>
        <td style="text-align:center">2.5 credits</td>
        <td style="text-align:center">0.25 credits</td>
        <td style="text-align:center">12.5 credits</td>
      </tr>
      <tr>
        <td>GPT-5.6 Sol</td>
        <td style="text-align:center">125 credits</td>
        <td style="text-align:center">12.5 credits</td>
        <td style="text-align:center">750 credits</td>
      </tr>
      <tr>
        <td>Daybreak Blue</td>
        <td style="text-align:center">125 credits</td>
        <td style="text-align:center">12.5 credits</td>
        <td style="text-align:center">750 credits</td>
      </tr>
      <tr>
        <td>Daybreak Red</td>
        <td style="text-align:center">312.5 credits</td>
        <td style="text-align:center">31.25 credits</td>
        <td style="text-align:center">1875 credits</td>
      </tr>
      <tr>
        <td>GPT-5.6 Terra</td>
        <td style="text-align:center">50 credits</td>
        <td style="text-align:center">5 credits</td>
        <td style="text-align:center">300 credits</td>
      </tr>
      <tr>
        <td>GPT-5.6 Luna</td>
        <td style="text-align:center">5 credits</td>
        <td style="text-align:center">0.5 credits</td>
        <td style="text-align:center">30 credits</td>
      </tr>
      <tr>
        <td>GPT-6 Rosalind Research *</td>
        <td style="text-align:center">250 credits</td>
        <td style="text-align:center">25 credits</td>
        <td style="text-align:center">1,250 credits</td>
      </tr>
      <tr>
        <td>GPT-5.5 Rosalind Research</td>
        <td style="text-align:center">125 credits</td>
        <td style="text-align:center">12.5 credits</td>
        <td style="text-align:center">625 credits</td>
      </tr>
      <tr>
        <td>GPT-5.5 Rosalind Discovery</td>
        <td style="text-align:center">125 credits</td>
        <td style="text-align:center">12.5 credits</td>
        <td style="text-align:center">625 credits</td>
      </tr>
      <tr>
        <td>GPT-Image-2 (image)</td>
        <td style="text-align:center">200 credits</td>
        <td style="text-align:center">50 credits</td>
        <td style="text-align:center">750 credits</td>
      </tr>
      <tr>
        <td>GPT-Image-2 (text)</td>
        <td style="text-align:center">125 credits</td>
        <td style="text-align:center">31.25 credits</td>
        <td style="text-align:center">250 credits</td>
      </tr>
    </tbody>
    <tfoot>
      <tr>
        <td colspan="4" style="text-align:center">
          A typical Codex task with GPT-6.2 Sol may use 2–15 credits.
        </td>
      </tr>
      <tr>
        <td colspan="4" style="text-align:center">
          For USD usage-based billing at Standard speed, GPT-6.3 Astra and
          GPT-6.2 Astra each cost $8 per million input tokens, $0.40 per million
          cached input tokens, and $40 per million output tokens. GPT-6.2 Sol
          costs $2, $0.10, and $10 per million input, cached input, and output
          tokens, respectively. See
          [Speed](./agent-configuration/speed.md) for availability
          and billing details.
        </td>
      </tr>
      <tr>
        <td colspan="4" style="text-align:center">
          Daybreak access requires [Trusted Access for
          Cyber](./cyber-safety.md#trusted-access-for-cyber) approval.
          Daybreak Blue uses GPT-5.6 Sol credit rates. Daybreak Red requires
          separate approval and provisioning.
        </td>
      </tr>
    </tfoot>
  </table>

\* GPT‑6 Rosalind Research promotional pricing is available at least through December 31, 2026.

The GPT-5.6 Sol promotion for purchased credits ran at least through
November 21, 2026, and has now ended. For past usage, the rates in effect at
the time still apply.

[Learn more about credits in ChatGPT Plus and
Pro.](https://help.openai.com/en/articles/12642688)

[Learn more about credits in ChatGPT Business, Enterprise, and
Edu.](https://help.openai.com/en/articles/11487671-flexible-pricing-for-the-enterprise-edu-and-business-plans)

For Business and Enterprise/Edu credit billing, use the [credit-based rate card](https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu-credit-based-pricing). If your Enterprise agreement specifies usage-based billing in USD, use the [Enterprise USD rate card](https://help.openai.com/en/articles/20001415-chatgpt-rate-card-enterprise-token-based-pricing) and your agreement instead. Workspace administrators can also review [ChatGPT usage and cost](./enterprise/chatgpt-work-usage-and-cost.md#understand-tokens-and-credits).

## Invite friends and coworkers

Eligible users can send Codex invitations from the profile menu in the
lower-left corner of the app. Choose **Invite a friend** on an eligible personal
plan or **Invite a coworker** in an eligible Business workspace, enter the
recipient's email address, and send the invitation.

The invitation dialog shows the current reward, recipient requirements, invite
limits, and when rewards expire for your plan or promotion. Personal and
Business referral programs have separate rewards and eligibility rules.
Referrals aren't currently available for ChatGPT Enterprise.

Business referrals use separate shared-workspace credit rewards; review the
[current terms](https://help.openai.com/en/articles/20001271) before you send an
invitation.

## Frequently asked questions

### How much does Sites cost?

Sites is available in public beta on eligible plans. Availability depends on your region and workspace settings.

We plan to show your Sites hosting usage in the app starting January 1, 2027. Hosting is free through January 31, 2027. We plan to start charging Plus, Pro, and Business customers for hosting usage above their monthly allowance on February 1, 2027. Enterprise billing follows your organization’s agreement.

See [Sites usage and cost](./sites/usage-and-cost.md) for plan allowances, hosting rates, and a monthly cost estimate.

### How much does Voice cost?

Voice in Desktop uses your existing Codex usage budget at $0.05 per
minute.

GPT-Live manages the live conversation. The model handling your task is billed
separately at its applicable token rates. Voice and tasks share your plan's usage
limits.

For Business, Edu, and Enterprise workspaces with credit-based billing, desktop
voice costs 1.25 credits per minute. This rate also applies when Plus and Pro
users spend additional credits. ChatGPT Voice in Desktop isn't available via API
key.

<SkydivePricingDraft />

### What happens when you hit usage limits?

If you reach a limit during a Codex turn, check your [usage
dashboard](https://chatgpt.com/codex/settings/usage) to see when the limit
resets. If you use up your shared allowance on Plus, Pro, or Business, you
can still start a text chat on Instant in ChatGPT.

On Plus and Pro, if you keep using Codex after you reach your included
limit, eligible requests can automatically use [credits you already
have](https://help.openai.com/en/articles/12642688). You can also buy more
credits without changing plans.

Business, Edu, and Enterprise plans with [flexible
pricing](https://help.openai.com/en/articles/11487671-flexible-pricing-for-the-enterprise-edu-and-business-plans)
can purchase additional workspace credits to continue working.

All users may also run extra local chats using an API key, with usage charged at
[standard API rates](https://platform.openai.com/docs/pricing).

<a id="image-generation-usage-limits"></a>

### How does image generation count toward usage limits?

Built-in image generation in Codex counts toward the same limits as local
messages and cloud chats. On average, generating an image uses 3–5 times as
much of your allowance as a similar turn without an image, depending on image
quality and size. After you reach your included limits, you can use
[credits](#credits-overview) on eligible plans.

The Free plan doesn't include built-in image generation in Codex. You can
still [create images in ChatGPT](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq)
with separate limits.

If you use Codex with an API key, [API pricing](https://developers.openai.com/api/docs/pricing) applies
instead of your ChatGPT limits.

### Where can I see my current usage limits?

You can find your current limits in the [usage
dashboard](https://chatgpt.com/codex/settings/usage). If you want to see your
remaining limits during an active Codex CLI session, you can use `/status`.

Check the dashboard every week or two to understand your pace and remaining
capacity. If usage is higher than expected, consider whether a smaller model or
tighter task scope would still produce a useful result.

### What counts as Code Review usage?

Code Review usage applies only when Codex runs reviews through GitHub, for
example, when you tag `@Codex` for review in a pull request or enable automatic
reviews on your repository. Reviews run locally or outside of GitHub count
toward your general usage limits.

### What can I do to make my usage limits last longer?

The local-message counts above are estimates; the token table lists credit
rates per million tokens. To make your usage allowance last longer, try these
tips:

- **Control the size of your prompts.** Be precise with the instructions you
  give the agent, but remove unnecessary context.
- **Limit source material.** Provide only relevant files and, when possible,
  narrow the sources or date range.
- **Match the output to the need.** Define the audience, format, and length, and
  separate required work from optional improvements.
- **Reduce the size of your AGENTS.md.** If you work on a larger project, you
  can control how much context you inject through AGENTS.md files by [nesting
  them within your repository](./agent-configuration/agents-md.md#layer-project-instructions).
- **Limit the number of MCP servers you use.** Every
  [MCP](./extend/mcp.md) server adds more context to your messages and uses
  more of your limit. Disable MCP servers when you don’t need them.

For guidance on choosing and scoping tasks, see [Use ChatGPT
efficiently](./prompting.md#use-work-efficiently).

## Feature availability

GPT-6.3 Astra and GPT-6.2 Sol are available on Plus, Pro, Business, Enterprise,
and Edu in ChatGPT on the web, mobile, and desktop, and in the Codex app
and CLI. As GPT-6.3 Astra rolls out, check the model picker or use `/model` in
the Codex CLI to see which models you can use.

In managed workspaces, access depends on [workspace model settings](./enterprise/workspace-model-availability.md).
API-key access follows [API model availability](https://developers.openai.com/api/docs/models).

[GPT-6.1 Terra](./models.md#app-gpt-61-terra) is available for supported tasks in ChatGPT and Codex on
Plus, Pro, Business, Enterprise, and Edu plans. It does not support
UAE inference residency. The models you can select depend on your workspace and administrator controls.

### Access and surfaces

| Feature | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Education | API Key |
| --- | --- | --- | --- | --- | --- |
| [Codex cloud](./cloud.md) | Yes | Yes | Yes | Yes | No |
| [Multi-step tasks in ChatGPT on the web](./use-chatgpt-for-work.md) | Yes | Yes | Yes | Yes | No |
| [ChatGPT desktop app for local chats](./app.md) | Yes | Yes | Yes | Yes | Yes |
| [Codex CLI](https://developers.openai.com/codex/cli) | Yes | Yes | Yes | Yes | Yes |
| [IDE extension](https://developers.openai.com/codex/ide) | Yes | Yes | Yes | Yes | Yes |
| [Codex SDK, `codex exec`, and scriptable workflows](./codex-sdk.md) | Yes | Yes | Yes | Yes | Yes |
| [Codex access tokens for trusted automation](./enterprise/access-tokens.md) | No | No | Yes | Yes | No |
| [ChatGPT for Excel](https://help.openai.com/articles/20001063) | Yes | Yes | Yes | Yes | No |
### Models and multimodal

| Feature | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Education | API Key |
| --- | --- | --- | --- | --- | --- |
| [GPT-6.3 Astra and GPT-6.2 Sol](./models.md) | Yes | Yes | Yes | Yes | Yes |
| [GPT-6.1 Terra](./models.md) | Yes | Yes | Yes | Yes | Yes |
| [GPT-6 Sol and Luna](./models.md) | Yes | Yes | Yes | Yes | Yes |
| [Fast mode](./agent-configuration/speed.md) | Yes | Yes | Yes | Yes | Yes |
| [Ultrafast (eligible Pro, Enterprise, and Edu plans)](./agent-configuration/speed.md#ultrafast-mode) | No | Yes | No | Yes | Yes |
| [Image generation and editing](./image-generation.md) | Yes | Yes | Yes | Yes | Yes |
| [Voice dictation](./prompting.md#use-voice-dictation) | Yes | Yes | Yes | Yes | No |
| [ChatGPT Voice](./features/voice.md) | Yes | Yes | Yes | Yes | No |
| [Web search](./web-search.md) | Yes | Yes | Yes | Yes | Yes |
### Local features

| Feature | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Education | API Key |
| --- | --- | --- | --- | --- | --- |
| [Composer predictions (beta)](./features/composer-predictions.md) | No | Limited | No | No | No |
| [Local code review with `/review`](./prompting.md#do-a-local-code-review) | Yes | Yes | Yes | Yes | Yes |
| [Auto-review for approval requests](./sandboxing/auto-review.md) | Yes | Yes | Yes | Yes | Yes |
| [Sandboxing and permission controls](./permissions.md) | Yes | Yes | Yes | Yes | Yes |
| [Project and standalone scheduled tasks](./automations.md) | Yes | Yes | Yes | Yes | Yes |
| [Scheduled tasks](./automations.md) | Yes | Yes | Yes | Yes | Yes |
| [Worktrees and built-in Git tools](./environments/git-worktrees.md) | Yes | Yes | Yes | Yes | Yes |
| [Local environments and repeatable actions](./environments/local-environment.md) | Yes | Yes | Yes | Yes | Yes |
| [Appshots](./appshots.md) | Yes | Yes | Yes | No | Yes |
### Browser and remote control

| Feature | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Education | API Key |
| --- | --- | --- | --- | --- | --- |
| [Built-in browser previews and comments](./browser.md) | Yes | Yes | Yes | Yes | Yes |
| [Computer Use in the browser](./browser.md) | Limited | Limited | Limited | Limited | Limited |
| [Use ChatGPT with Chrome](./chrome-extension.md) | Limited | Limited | Limited | Limited | Limited |
| [Computer Use](./computer-use.md) | Limited | Limited | Limited | Limited | Limited |
| [Record & Replay (macOS)](./extend/record-and-replay.md) | Limited | Limited | Limited | Limited | Limited |
| [SSH remote connections](./remote-connections.md#connect-to-an-ssh-host) | Yes | Yes | Yes | Yes | Yes |
| [Mobile remote control](./remote-connections.md) | Yes | Yes | Yes | Yes | No |
| [Browser in ChatGPT Web](./browser.md) | Yes | Yes | Yes | Yes | No |
### Customization and extensions

| Feature | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Education | API Key |
| --- | --- | --- | --- | --- | --- |
| [Custom instructions with `AGENTS.md`](./agent-configuration/agents-md.md) | Yes | Yes | Yes | Yes | Yes |
| [Skills](./build-skills.md) | Yes | Yes | Yes | Yes | Yes |
| [Plugins](./plugins.md) | Yes | Yes | Yes | Yes | Limited |
| [Plugin sharing](https://developers.openai.com/plugins/build/plugins#share-a-local-plugin-with-your-workspace) | Yes | Yes | Yes | Yes | No |
| [Connectors](./plugins.md) | Yes | Yes | Yes | Yes | No |
| [MCP](./extend/mcp.md) | Yes | Yes | Yes | Yes | Yes |
| [Subagents and custom agents](./agent-configuration/subagents.md) | Yes | Yes | Yes | Yes | Yes |
| [Memories](./customization/memories.md) | Limited | Limited | Limited | Limited | Limited |
| [Computer History](./customization/computer-history.md) | No | Yes | Yes | Yes | No |
### Cloud and integrations

| Feature | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Education | API Key |
| --- | --- | --- | --- | --- | --- |
| [Codex cloud chats](./cloud.md) | Yes | Yes | Yes | Yes | No |
| [Cloud environments and setup scripts](./environments/cloud-environment.md) | Yes | Yes | Yes | Yes | No |
| [Cloud agent internet access controls](./cloud/internet-access.md) | Yes | Yes | Yes | Yes | No |
| [Sites](./sites.md) | Yes | Yes | Yes | Yes | No |
| [GitHub code review and automatic PR reviews](./third-party/github.md) | Yes | Yes | Yes | Yes | No |
| [Slack cloud integration](./third-party/slack.md) | Yes | Yes | Yes | Yes | No |
| [Linear cloud integration](./third-party/linear.md) | Yes | Yes | Yes | Yes | No |
### Admin, security, and analytics

| Feature | ChatGPT Plus | ChatGPT Pro | ChatGPT Business | Enterprise / Education | API Key |
| --- | --- | --- | --- | --- | --- |
| [SAML SSO, MFA, and workspace user management](./enterprise/admin-setup.md) | No | No | Yes | Yes | No |
| [`requirements.toml` managed config](./enterprise/managed-configuration.md) | Yes | Yes | Yes | Yes | Yes |
| [Cloud-managed config policies](./enterprise/managed-configuration.md#cloud-managed-requirements) | No | No | Yes | Yes | No |
| [ChatGPT workspace RBAC and custom roles](./enterprise/roles-and-workspace-permissions.md) | No | No | No | Yes | No |
| [SCIM, EKM, and domain verification](./enterprise/admin-setup.md#enterprise-grade-security-and-privacy) | No | No | No | Yes | No |
| [Enterprise retention and residency controls](./enterprise/admin-setup.md#enterprise-grade-security-and-privacy) | No | No | No | Yes | No |
| [No training on API or business data by default](https://openai.com/business-data/) | No | No | Yes | Yes | Yes |
| [Analytics dashboard](./enterprise/workspace-analytics.md) | No | No | No | Yes | No |
| [Analytics API](./enterprise/analytics-api.md) | No | No | No | Yes | No |
| [Compliance API and audit logs](./enterprise/compliance-api.md) | No | No | No | Yes | No |
| [Codex Security for connected GitHub repositories](./security.md) | No | No | No | Yes | No |

<div
  id="codex-plan-region-limits"
  className="not-prose mt-3 text-sm text-secondary"
>
  <sup>*</sup> Feature is currently limited to only specific regions. Check the
  individual feature documentation to learn more about geographic restrictions.

<div
  id="codex-plan-plugin-limits"
  className="not-prose mt-1 text-sm text-secondary"
>
  <sup>†</sup> Some first party plugins are not available.