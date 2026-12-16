# Workspace analytics

> For the complete documentation index, see [llms.txt](https://learn.chatgpt.com/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

Use ChatGPT workspace analytics for broad workspace adoption. Use Codex
analytics for Codex-focused reporting. Use the Analytics API for programmatic
aggregates and the Compliance API for auditable records.

These reporting surfaces don't grant product access or set runtime policy. See
[Roles and workspace permissions](./roles-and-workspace-permissions.md)
for the administration boundaries.

## Choose a reporting surface

| Surface                     | Use it for                                                    | Contract owner                                                                                                         |
| --------------------------- | ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| ChatGPT workspace analytics | Interactive, workspace-wide adoption and engagement reporting | [Workspace analytics Help Center guidance](https://help.openai.com/en/articles/10875114)                               |
| Codex analytics             | Interactive reporting focused on Codex adoption and activity  | The authenticated [Codex analytics dashboard](https://admin.openai.com/analytics/codex)                                |
| Analytics API               | Programmatic, aggregated Codex reporting                      | The [Codex Analytics API reference](https://chatgpt.com/public/admin/api-reference#tag/Codex%20Enterprise%20Analytics) |
| Compliance API              | Audit, security, legal, and investigation records             | The [Admin API reference](https://chatgpt.com/public/admin/api-reference)                                              |

## Review ChatGPT workspace analytics

ChatGPT workspace analytics provides an interactive view of adoption and
engagement across supported workspace features. Availability, roles, dashboard
sections, freshness, privacy behavior, and export formats can change. Use
[Workspace analytics for ChatGPT Enterprise and Edu](https://help.openai.com/en/articles/10875114)
for current coverage and procedures.

Treat downloaded reports as identifiable organizational data.
Apply the organization's access, storage, and retention policy instead of
assuming that an export has the same privacy characteristics as an aggregated
dashboard.

### Read Chat and Work usage in the combined view

In **Admin Console > Permissions**, look for **Try new admin experience
for unified Chat and Work** under the saved preview setting. If available,
select it to preview reports without enrolling members in the beta.
In the banner, select **View usage overview**, then open **Chat**.

Under **Daily active users**, select **Group by type** to compare
**Non-agentic Chat** (Instant) with **Agentic Chat** (higher reasoning).

A member who uses both modes on the same day can appear in both groups.
Adding the two counts can overstate the number of unique users. To review
Codex activity, open the **Codex** tab.

These counts measure activity. To estimate costs, check
[how your plan bills each request](./chatgpt-work-usage-and-cost.md#explain-usage-in-the-combined-composer).

## Review Codex analytics

The authenticated [Codex analytics dashboard](https://admin.openai.com/analytics/codex)
focuses on Codex reporting. Use it for interactive exploration, not as a stable
schema contract. Dashboard categories, fields, filters, and export formats can
change independently of this page.

For a walkthrough of the Insights dashboard, see
[Usage Insights](./usage-insights.md).
Explore Use cases and Tasks, compare activity with consumption and reach, and
open a category to understand its details.

For automated reporting, use the [Analytics API](./analytics-api.md)
and follow its API reference. For auditable records, use the
[Compliance API](./compliance-api.md).

## Interpret reporting data

Keep these boundaries in mind:

- ChatGPT workspace analytics and Codex analytics cover different product
  scopes.
- Aggregated analytics and audit records serve different purposes and have
  separate contracts.
- Analytics describes activity; it doesn't grant access or change runtime
  permissions.
- [ChatGPT usage limits and spend controls](./usage-limits.md) are
  a separate, plan-dependent workspace boundary.