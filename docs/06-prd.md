# Product Requirements Document

## Product

**Orbit v1 — Guided activation and support discovery**

## Objective

Increase early meaningful progress by helping students complete priority tasks and reach an appropriate support action through a transparent, controllable experience.

## Success measures

| Type | Measure | Initial target |
|---|---|---:|
| North Star | Eligible students completing a meaningful support action within 7 days | +9 percentage points |
| Activation | Seven-day onboarding completion | +6 percentage points |
| Journey | Help-to-action conversion | +9 percentage points |
| Service | Accepted-to-completed support action | +6 percentage points |
| Quality | Incorrect-route rate | <5% |
| Guardrail | Reminder opt-out | No material deterioration |
| Guardrail | Median staff handling time | No material increase |
| Trust | Prompt trust score | ≥4.0/5 |

## User stories and acceptance criteria

### Guided activation

**As a student beginning a study period, I want to see the next meaningful tasks in sequence so that I can make progress without interpreting the entire process.**

Acceptance criteria:

- Shows no more than five active priority tasks.
- Explains why each task matters and its genuine deadline.
- Confirms completion and identifies the next action.
- Provides an accessible alternative when a task cannot be completed digitally.
- Never represents an estimated deadline as a regulatory deadline.

### Need-language support finder

**As a student facing a problem, I want to describe the situation in familiar language so that I can reach an appropriate route.**

Acceptance criteria:

- Uses approved need categories and plain language.
- Shows the service, reason for routing and expected response.
- Allows correction before any information is shared.
- Provides a general human route when confidence is insufficient.
- Records routing outcome for quality review.

### Transparent support invitation

**As a student receiving a prompt, I want to know why it appeared and control what happens next so that I can make an informed choice.**

Acceptance criteria:

- States the limited product signal that triggered the invitation.
- Does not claim to know motivation, wellbeing or likely continuation.
- Requires affirmative acceptance before context is shared.
- Makes decline and preference change equally accessible.
- Stores the consent version and action for audit.

### Warm handoff

**As a student who accepts support, I want the receiving team to have the context I agreed to share so that I do not repeat the journey.**

Acceptance criteria:

- Shares only approved fields required by the receiving service.
- Confirms route, ownership, expected response and contact method.
- Allows students to view the shared summary.
- Prevents duplicate open referrals for the same situation.
- Provides status and resolution confirmation.

## Non-functional requirements

- Conform to WCAG 2.2 AA and institutional accessibility standards.
- Use pseudonymous analytics identifiers and documented retention.
- Encrypt data in transit and at rest.
- Apply least-privilege role access and auditable administrative action.
- Support peak onboarding traffic with defined service objectives.
- Degrade safely to direct support links if integrations are unavailable.
- Provide product-event completeness and data-quality monitoring.

## Dependencies

- Approved task and service taxonomy
- Student identity and authentication
- Consented CRM or case-management handoff
- Notification preferences
- Support-service capacity and ownership
- Privacy, security and accessibility approval

## Release gates

- Critical journeys pass accessibility testing.
- Routing accuracy meets the agreed pilot threshold.
- No unresolved critical security or privacy finding remains.
- Staff capacity and escalation routes are confirmed.
- Instrumentation and guardrail monitoring are live.
- The pilot has a stop rule and named decision owner.
