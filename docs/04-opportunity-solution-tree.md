# Opportunity Solution Tree

## Outcome

**Increase the percentage of eligible students who complete a meaningful support action within seven days.**

```mermaid
flowchart TD
    A["Meaningful action within 7 days"] --> B["Know the next task"]
    A --> C["Find appropriate help"]
    A --> D["Trust the prompt"]
    A --> E["Complete the handoff"]
    B --> B1["Guided checklist"]
    B --> B2["Calendar-aware reminder"]
    C --> C1["Need-language finder"]
    D --> D1["Explanation and data controls"]
    E --> E1["Warm handoff"]
```

## Opportunity assessment

| Opportunity | Evidence strength | Outcome connection | Key risk |
|---|---|---|---|
| See and sequence priority tasks | Medium | Improves activation and reduces avoidable friction | Becomes another administrative list |
| Describe a need without knowing the service | Medium | Improves help-to-action conversion | Incorrect routing |
| Choose reminder timing | Low–medium | Improves completion without increasing noise | Notification fatigue |
| Understand why a prompt appeared | Medium | Protects trust and informed choice | Explanation is too vague |
| Transfer consented context | Medium | Reduces abandonment at handoff | Excessive information sharing |
| Automate individual risk prediction | Low | Uncertain causal link | Privacy, fairness and high-stakes misuse |

## Solution tests

Solutions are treated as bets. The team first tests the smallest assumption:

- Can students identify the next meaningful task in a prototype?
- Does need-language routing outperform a department directory?
- Do students understand and use reminder preferences?
- Does explanation increase trust without suppressing useful uptake?
- Can staff complete a warm handoff within existing capacity?

## Decision

Build and instrument guided activation and need-language support discovery first. Place warm handoff and data controls next. Do not progress automated predictive classification until real causal, fairness and governance evidence exists.
