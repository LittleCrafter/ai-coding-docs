# Xiaomi MiMo API Platform 

## V2.2.8 (2026-12-24)

**Support System Upgrade: Online Support & Ticket Center Released**

- Online Support: 24/7 AI-powered instant assistance with immediate answers to common questions; unresolved issues can be seamlessly escalated to a ticket.

- Ticket Center: online submission of requests regarding technical support, billing inquiries, custom terms, and more. Real-time tracking, milestone alerts, and full history traceability.

## V2.2.7 (2026-12-17) 

**Corporate Bank Transfers Now Supported for Enterprise Account Top-Ups**

- Users who have completed enterprise identity verification can now top up their Open Platform accounts via corporate bank transfers. On the “Account Balance” page, users can select a transfer amount, obtain a dedicated bank account number, and complete the transfer from their corporate bank account.

## V2.2.4（2026-12-08） 

**Corporate Cooperation Agreement Online Application Launched**

- Enterprise customers can submit contract applications online to obtain stamped agreements with standard terms, which serve as compliant supporting documents for corporate payments, accounting and audits. Agreements support preview; standard terms are non-editable. Please contact our team for assessment should custom terms be required.

## V2.2.3（2026-11-19） 

**TokenPlan now supports UltraSpeed, the ultra-fast flagship reasoning model, for a limited time**

- TokenPlan Pro and Max plans now offer MiMo-V2.6-Pro-UltraSpeed for a limited time, combining flagship-level intelligence with faster responses for more efficient model calls and smoother interactions.

## V2.2.2（2026-11-12） 

**Support for refund revocation**

- After a refund request is submitted, the full refund can be revoked before the system initiates the refund, with a limit of one revocation per natural day (UTC 00:00–24:00). Upon revocation, the refunded amount will be immediately returned to the account balance, and the model will resume normal invocation.

## V2.2.1（2026-11-05） 

**Batch API Result File Download Optimization**

- After a Batch task finishes processing, the result file takes some time to be assembled (depending on the data volume). During this period, clicking the download button now shows a status message so users know the current file state: **"File is being generated. Please try downloading again later."** 

## V2.2.0（2026-11-03） 

**Launch of Billing Query OpenAPI**

- **Daily Usage & Daily Billing Query:** Query the token usage, request count, and consumption amount of models and plugins on a daily basis; the bill breaks down into original price, discount reduction, bonus write-off, and final actual payment amount, which is suitable for cost allocation and financial reconciliation.

- **Balance & Package Remaining Query:** It supports real-time query of cash balance, bonus balance, credit control balance and remaining package resources, which facilitates the integration of balance warning and automatic recharge reminder, making the consumption progress clear and controllable.

## V2.1.0 (2026-9-22) 

 **Batch Inference (Batch API) & Team Edition TokenPlan Feature Launched**

- Batch Inference：Batch Inference is an offline solution for processing large volumes of data that don't require real-time responses. With an OpenAI-compatible API, it's ideal for use cases such as model evaluation, data labeling, and batch regression testing. You can create asynchronous tasks via the SDK or the console.

- Team TokenPlan：A model subscription service tailored for development teams and enterprises. It retains all the benefits of the individual plan at the same price; enables unified management of seats, usage and billing for more comprehensive team administration; and allows your team to focus on delivery with clear and controllable costs.

## 2026-9-15 In-App Messages Now Available

Platform announcements and system notifications are now delivered  in real time via in-app messages, ensuring that no critical updates go unnoticed.

## 2026-6-23 Support for OpenAI Responses API

Supports OpenAI Responses API-compatible endpoints, enabling integration with coding tools such as Codex.

## 2026-6-11 Refer & earn New Upgrade

Invite friends to buy their first Token Plan. You get cash back, and they get a first-order discount.

## 2026-4-29 Refer & earn New Release

Invite builders to try Xiaomi's flagship MiMo V2.5 — sign up to instantly get $2 in trial credits, redeemable for API calls (Token Plan not supported).

## 2026-4-23 Token Plan Auto-Renewal Now Available

- Monthly and annual subscription plans available, with options to renew your current plan or upgrade to a new one.

- Five new models added to all plans: **mimo-v2.5-pro、mimo-v2.5、mimo-v2.5-tts-voiceclone、mimo-v2.5-tts-voicedesign、mimo-v2.5-tts.** 

- Tiered token consumption based on context length has been removed for all models (previously 2x consumption for 256K–1M context).

- Multiple limited-time promotions are now available:

   - **Returning user bonus** : exclusive "usage reset" reward for existing users.

   - **First-time auto-renewal discount** : new users who have never subscribed get 23% off; returning users enabling auto-renewal for the first time get 30% off. This discount cannot be combined with the first-purchase discount. Limited to one per account.

   - **Annual plan savings** : 12% off compared to monthly auto-renewal. First-purchase and first-time auto-renewal discounts do not apply to annual plans.

   - **Off-peak discount rate** : 0.8x token consumption during off-peak hours (12:00 AM – 8:00 AM Beijing Time / 4:00 PM – 12:00 AM UTC).

## 2026-4-3 Token Plan New Release

- Offers four tiers of packages, a unified Credit quota system, calculates consumption based on Token usage, and supports package upgrades and usage queries 

- Flexibly call mimo-v2-pro / omni / tts, sharing quota

- Compatible with mainstream AI programming tools: OpenClaw | Claude Code | OpenCode | Kilocode | Cline... 

## 2026-03-03 mimo-v2-flash Update

**Model Plugin Capabilities**

- mimo-v2-flash supports Web Search tool to access real-time public network information

## 2026-02-10 Real-name authentication of enterprises and corporate payment functions are launched 

**Real-name authentication of enterprise accounts and  domestic non-mainland users**

- Added real-name authentication for enterprises

- Added real-name authentication for domestic non-mainland users

- Changed the account that supports real-name authentication to an enterprise account

**B2B corporate online banking top-up**

- Corporate accounts support payment through corporate online banking

- Support corporate order refunds and invoicing

## 2026-01-26 Billing Function Launched

**Model inference service billing**

- The model inference service is billed based on token consumption, and supports viewing and downloading bills and checking real-time balance.

## 2026-01-20 The Recharge Function Launched

**Recharge and invoicing**

- Domestic users: Personal real-name authentication.

- Global users: Recharge, refund, invoicing, balance alerts, metering and billing, and billing.

**Bill details**

- Existing users' free credit will be automatically credited, and new users will receive free credit upon registration.

## 2025-12-16 Xiaomi MiMo API Open Platform Released

**API Key Management and Usage Tracking**

- Supports quick creation and configuration of API keys in the console to achieve model call authentication.

- Real-time viewing and export of usage data such as token consumption and call count.

**One-stop developer documentation center**

- Provides a quick guide to getting started with the platform, model API documentation, and integration extension methods

- Includes model introduction, debugging examples, and troubleshooting scenarios
