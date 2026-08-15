# Metrics and event taxonomy

## Measurement philosophy

Orbit measures progress and service quality rather than attention. A page view or notification open may explain behaviour but is not treated as value.

## Metric hierarchy

### North Star

**Meaningful support action completed within seven days**

Numerator: eligible students who complete an agreed human or self-service action within seven days of invitation or self-identified need.

Denominator: eligible students with consented product use during the measurement window.

### Outcomes

- First-term continuation
- Week-four meaningful activity
- Student-reported confidence in next steps

These outcomes change slowly and have many causes. Product analysis does not attribute them to Orbit without an appropriate experiment.

### Inputs

- Seven-day onboarding completion
- Key-task completion
- Help-to-action conversion
- Accepted-to-completed support rate
- Median support response time

### Guardrails

- Incorrect-route rate
- Reminder opt-out rate
- Staff handling time and queue volume
- Support coverage gap between monitored product segments
- Trust and explanation comprehension
- Accessibility task success

## Event design

Every event has a precise trigger, minimum required properties, product question and data classification in `data/event_taxonomy.csv`.

Key rules:

- Event names describe completed behaviour in a consistent tense.
- Timestamps use UTC and retain source-system time where required.
- User identity is pseudonymous in analytics.
- Sensitive properties are not copied into general analytics tools.
- Consent version accompanies support and data-preference events.
- Schema changes are versioned and tested before release.

## Data-quality controls

| Control | Threshold |
|---|---:|
| Required event completeness | ≥98% |
| Duplicate event rate | <0.5% |
| Invalid required property | <1% |
| Processing delay for operational metrics | <30 minutes |
| Unexplained day-over-day volume change | Investigate above ±20% |

## Analysis limits

- Funnel association is not causal impact.
- Continuation is affected by academic, financial and personal conditions outside product control.
- Segment gaps require investigation of product and service operation; they do not describe individual capability.
- Small samples are suppressed or combined according to governance rules.

## Ownership

The Product Manager owns metric definitions; Analytics owns calculation quality; service owners own operational measures; Privacy and Responsible Product leads approve sensitive-event use. Definitions are reviewed before each experiment and major release.
