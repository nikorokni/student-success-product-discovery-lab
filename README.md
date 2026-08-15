# Student Success Product Discovery & Analytics Lab

[![CI](https://github.com/nikorokni/student-success-product-discovery-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nikorokni/student-success-product-discovery-lab/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-product%20analytics-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-2F855A)

An end-to-end product discovery and analytics case study for **Orbit**, a fictional student-success product designed to help students recognise disengagement early and connect with appropriate human support.

The repository demonstrates the complete Product Manager workflow: problem framing, synthetic research, JTBD, journey and funnel analysis, opportunity mapping, PRD, prioritisation, product analytics, experimentation, roadmap, adoption and responsible-product controls.

> **Portfolio case study:** Orbit, Northbridge University and all research and data are fictional. No real student, university or user data is included. Synthetic interviews are labelled as such and are not presented as real primary research.

## Product challenge

Students often experience small points of friction—unclear first steps, competing commitments, difficulty finding help—that compound before support teams can respond. Existing reporting is retrospective and operationally fragmented. Orbit tests a more useful product proposition:

> Help students complete the next meaningful step and reach the right human support early, without turning an imperfect behavioural signal into an automated high-stakes decision.

## Product strategy snapshot

| Dimension | Case-study position |
|---|---|
| Product | Orbit student-success companion |
| Primary users | New and returning students |
| Internal users | Student support and faculty services |
| North Star | Meaningful support action completed within 7 days |
| Primary outcome | First-term continuation |
| Discovery approach | Synthetic interviews + behavioural funnel analysis |
| Delivery model | Outcome-based product trio |
| Data | Deterministic synthetic dataset; 1,500 records |

## What this project demonstrates

- Problem framing and product vision linked to measurable outcomes
- Synthetic user-research design, interview synthesis and Jobs-to-be-Done
- Student journey, activation funnel, cohort and segment analysis
- Opportunity Solution Tree and evidence-based prioritisation
- PRD, user stories, acceptance criteria and non-functional requirements
- RICE scoring, Now/Next/Later roadmap and trade-off decisions
- Product metric tree, event taxonomy and dashboard design
- A/B test hypotheses, minimum detectable effect and guardrail metrics
- Go-to-market, adoption and service-operating model
- Privacy, fairness, accessibility and human-review controls

## Interactive dashboard

The Streamlit app provides five views:

1. **Outcome overview** — North Star, continuation, activation and response time
2. **Journey funnel** — onboarding-to-support conversion and segment drop-off
3. **Cohorts & segments** — engagement, continuation and support coverage
4. **Discovery & priorities** — evidence, opportunities and RICE decisions
5. **Experiments & guardrails** — hypotheses, outcome measures and ethical controls

```mermaid
flowchart TD
    A["Research evidence"] --> B["Opportunities"]
    B --> C["Product bets"]
    C --> D["Instrumented experiments"]
    D --> E["Outcome and guardrail review"]
    E --> B
```

## Repository map

```text
.
├── app.py                         # Product analytics dashboard
├── data/                          # Synthetic journeys and product registers
├── docs/                          # Discovery, strategy, PRD and launch artefacts
├── scripts/generate_synthetic_data.py
├── tests/test_product_data.py
├── requirements.txt
└── .github/workflows/ci.yml
```

## Core artefacts

| Artefact | Product question answered |
|---|---|
| [Case context](docs/00-case-context.md) | What problem is worth solving and what is out of scope? |
| [Research plan](docs/01-research-plan.md) | How would assumptions be tested with real users? |
| [Synthetic synthesis](docs/02-synthetic-research-synthesis.md) | What themes and unmet needs emerge in the fictional evidence? |
| [JTBD and proto-personas](docs/03-jtbd-and-proto-personas.md) | What progress are users trying to make? |
| [Opportunity Solution Tree](docs/04-opportunity-solution-tree.md) | Which opportunities connect to the outcome? |
| [Product strategy](docs/05-product-strategy.md) | Where will the product play and how will it win? |
| [PRD](docs/06-prd.md) | What will be built, for whom and under what acceptance criteria? |
| [Metrics and events](docs/07-metrics-and-event-taxonomy.md) | How will behaviour and outcomes be measured? |
| [Prioritisation and roadmap](docs/08-prioritisation-and-roadmap.md) | Why these bets and why now? |
| [Experiment plan](docs/09-experimentation-plan.md) | How will value be tested safely? |
| [Go-to-market](docs/10-go-to-market-and-adoption.md) | How will the product reach sustained use? |
| [Responsible product review](docs/11-privacy-fairness-accessibility.md) | How are privacy, fairness and accessibility protected? |

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Regenerate the deterministic synthetic dataset and run validation:

```bash
python scripts/generate_synthetic_data.py
python -m unittest discover -s tests -v
```

## Interpretation limits

- Relationships in the synthetic data are deliberately encoded for demonstration and are not causal findings.
- No model in this repository should be used to make decisions about real students.
- Segment comparisons are product-quality checks, not evidence of group characteristics.
- A production version would require ethics, privacy, information-security and institutional review.

## Author

**Niko Rokni** — Product and Project Management | Data and Technology Transformation

## Licence

Released under the [MIT License](LICENSE).
