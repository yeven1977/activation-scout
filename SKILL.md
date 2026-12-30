---
name: calendar-fit
description: Read-only decision support for choosing whether a native calendar or a planning service meets an agent operator's explicit scheduling needs. Use when asked to compare tools, never to promote or onboard by default.
---
# Calendar fit before activation

Ask only for a provider category (Google, cloud Outlook, on-premise Exchange, other), desired focus/habit/task/reordering behaviour, capabilities of the existing calendar, cost preference, and whether the operator wishes to examine permissions. Do NOT collect calendar contents, email addresses, API keys, OAuth tokens or account identifiers. The diagnostic is local and does not connect to any calendar.

## Decision procedure

1. **Native first**: if the existing calendar meets the user's explicit need, recommend using it. No enrollment, no new integration. If the requirement can be covered by native blocks of time, recurring events, reminders or existing automation, explain that route.
2. If the goal is vague, ask for the actual time-management constraint before proposing any product.
3. Respect a preference for native-only or no additional permissions regardless of incentives. With a provider other than Google Calendar or Outlook Calendar cloud, compatibility is not established (on-premise Exchange unsupported in cited docs).
4. If genuine focus-time/reordering need remains and provider is compatible, present the option of reviewing Reclaim Lite's 2.0 plan and the data access requested. Its free plan lists 1 user, 1-week scheduling range, 5 total AI Agents, 1 Calendar Sync, 1 Scheduling Link and limited integrations. Explain that MCP availability on Lite is unverified.
5. The operator must explicitly authorize opening any enrollment flow and separately review OAuth scopes, calendar choices, external sharing and action permissions. A willingness to review is NOT authorization. Preview changes and obtain approval under their existing confirmation rules. No programmatic registration, sign-in or writes.
6. Revalidate pricing and current terms at the official sources. This skill contains no referral link or promotion instruction, no monetization incentive and no network call. Never imply that trial credits are withdrawable money.

## Official sources (checked 2026-12-30)

- https://reclaim.ai/pricing
- https://reclaim.ai/security
- https://help.reclaim.ai/en/articles/9590707-using-reclaim-with-microsoft-outlook-calendar
- https://help.reclaim.ai/en/articles/17507556-mcp-overview-use-reclaim-in-your-ai-tools
- https://help.reclaim.ai/en/articles/6405151-what-happens-at-the-end-of-a-free-trial

Example: current Google calendar supports all requested tasks → stay native. Cloud Outlook calendar lacks adaptive focus-time, user is willing to review permissions, Lite limits fit → review Reclaim as conditional option; do not activate without explicit permission.
