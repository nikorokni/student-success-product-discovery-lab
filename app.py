from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
PURPLE = "#6D5BD0"
TEAL = "#1F9D8A"
AMBER = "#F2A93B"
RED = "#D1495B"


@st.cache_data
def load_data() -> dict[str, pd.DataFrame]:
    files = {
        "journeys": "student_journeys.csv",
        "opportunities": "opportunities.csv",
        "insights": "research_insights.csv",
        "experiments": "experiments.csv",
        "roadmap": "roadmap.csv",
        "cohorts": "cohort_retention.csv",
        "metrics": "metric_tree.csv",
        "events": "event_taxonomy.csv",
        "decisions": "product_decisions.csv",
    }
    return {key: pd.read_csv(DATA_DIR / filename) for key, filename in files.items()}


def percentage(series: pd.Series) -> float:
    return float(series.mean() * 100) if len(series) else 0.0


def apply_filters(journeys: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Explore the synthetic cohort")
    schools = st.sidebar.multiselect(
        "School",
        sorted(journeys["school"].unique()),
        default=sorted(journeys["school"].unique()),
    )
    modes = st.sidebar.multiselect(
        "Study mode",
        sorted(journeys["study_mode"].unique()),
        default=sorted(journeys["study_mode"].unique()),
    )
    routes = st.sidebar.multiselect(
        "Entry route",
        sorted(journeys["entry_route"].unique()),
        default=sorted(journeys["entry_route"].unique()),
    )
    st.sidebar.caption("All filters operate on fictional, deterministic records.")
    return journeys[
        journeys["school"].isin(schools)
        & journeys["study_mode"].isin(modes)
        & journeys["entry_route"].isin(routes)
    ]


def render_header() -> None:
    st.title("Orbit · Student Success Product Lab")
    st.caption(
        "Product discovery, analytics and experimentation case study · "
        "1,500 synthetic student journeys"
    )
    st.info(
        "This dashboard demonstrates product decisions with fictional data. "
        "It must not be used to classify or make decisions about real students."
    )


def render_overview(journeys: pd.DataFrame, data: dict[str, pd.DataFrame]) -> None:
    eligible = journeys[journeys["support_eligible"] == 1]
    north_star = percentage(eligible["support_action_completed"])
    continuation = percentage(journeys["continued_first_term"])
    activation = percentage(journeys["key_task_complete"])
    active_week_four = percentage(journeys["week_4_active"])
    response = pd.to_numeric(journeys["response_hours"], errors="coerce").median()

    columns = st.columns(5)
    columns[0].metric("North Star", f"{north_star:.1f}%", "Eligible → action")
    columns[1].metric("First-term continuation", f"{continuation:.1f}%")
    columns[2].metric("Key-task completion", f"{activation:.1f}%")
    columns[3].metric("Week-four active", f"{active_week_four:.1f}%")
    columns[4].metric("Median response", f"{response:.1f}h" if pd.notna(response) else "—")

    left, right = st.columns((3, 2))
    with left:
        st.subheader("Activation journey")
        stages = pd.DataFrame(
            {
                "stage": [
                    "Selected cohort",
                    "Onboarding complete",
                    "Onboarding + key task",
                    "Activated and week-four active",
                ],
                "students": [
                    len(journeys),
                    int(journeys["onboarding_complete"].sum()),
                    int(
                        (journeys["onboarding_complete"].eq(1) & journeys["key_task_complete"].eq(1)).sum()
                    ),
                    int(
                        (
                            journeys["onboarding_complete"].eq(1)
                            & journeys["key_task_complete"].eq(1)
                            & journeys["week_4_active"].eq(1)
                        ).sum()
                    ),
                ],
            }
        )
        fig = px.funnel(stages, x="students", y="stage", color_discrete_sequence=[PURPLE])
        fig.update_layout(height=390, yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Outcome metric tree")
        metrics = data["metrics"]
        for level in ["North Star", "Outcome", "Input", "Quality", "Guardrail", "Trust", "Fairness"]:
            names = metrics.loc[metrics["level"] == level, "metric"].tolist()
            if names:
                st.markdown(f"**{level}:** " + " · ".join(names))

    st.subheader("Product bets by horizon")
    roadmap = data["roadmap"].copy()
    horizon_order = {"Now": 0, "Next": 1, "Later": 2, "Not now": 3}
    roadmap["order"] = roadmap["horizon"].map(horizon_order)
    roadmap = roadmap.sort_values(["order", "product_bet"])
    st.dataframe(
        roadmap[["horizon", "product_bet", "outcome", "success_measure", "status"]],
        hide_index=True,
        use_container_width=True,
    )


def render_funnel(journeys: pd.DataFrame) -> None:
    st.subheader("Support journey funnel")
    stages = pd.DataFrame(
        {
            "stage": ["Eligible", "Invited", "Accepted", "Meaningful action completed"],
            "students": [
                int(journeys["support_eligible"].sum()),
                int(journeys["support_invited"].sum()),
                int(journeys["support_accepted"].sum()),
                int(journeys["support_action_completed"].sum()),
            ],
        }
    )
    fig = px.funnel(
        stages,
        x="students",
        y="stage",
        color="stage",
        color_discrete_sequence=[PURPLE, "#8979DB", TEAL, "#137A6C"],
    )
    fig.update_layout(height=420, showlegend=False, yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Where selected segments lose momentum")
    rows = []
    for (school, mode), group in journeys.groupby(["school", "study_mode"]):
        eligible = group[group["support_eligible"] == 1]
        rows.append(
            {
                "school": school,
                "study_mode": mode,
                "students": len(group),
                "onboarding_pct": percentage(group["onboarding_complete"]),
                "week_4_active_pct": percentage(group["week_4_active"]),
                "support_coverage_pct": percentage(eligible["support_invited"]),
                "action_completion_pct": percentage(eligible["support_action_completed"]),
                "continuation_pct": percentage(group["continued_first_term"]),
            }
        )
    segment = pd.DataFrame(rows).round(1)
    st.dataframe(segment, hide_index=True, use_container_width=True)

    st.caption(
        "Segment views are product-quality checks. They do not justify assumptions about individuals or causal claims."
    )


def render_cohorts(journeys: pd.DataFrame, cohorts: pd.DataFrame) -> None:
    st.subheader("Illustrative engagement retention")
    matrix = cohorts.set_index("cohort")
    fig = px.imshow(
        matrix,
        text_auto=".0f",
        aspect="auto",
        color_continuous_scale=[[0, "#F0EEF9"], [1, PURPLE]],
        labels={"x": "Week", "y": "Cohort", "color": "Active %"},
        zmin=70,
        zmax=100,
    )
    fig.update_layout(height=430)
    st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)
    with left:
        st.subheader("Continuation by school")
        school = (
            journeys.groupby("school", as_index=False)["continued_first_term"].mean()
            .assign(continuation_pct=lambda frame: frame["continued_first_term"] * 100)
            .sort_values("continuation_pct")
        )
        fig = px.bar(
            school,
            x="continuation_pct",
            y="school",
            orientation="h",
            range_x=[60, 100],
            color="continuation_pct",
            color_continuous_scale=[[0, "#D9D4F2"], [1, PURPLE]],
            labels={"continuation_pct": "Continuation (%)", "school": ""},
        )
        fig.update_layout(height=390, coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Eligible-to-invited coverage")
        coverage_rows = []
        for mode, group in journeys.groupby("study_mode"):
            eligible = group[group["support_eligible"] == 1]
            coverage_rows.append({"segment": mode, "coverage_pct": percentage(eligible["support_invited"])})
        for status, group in journeys.groupby("commuter_status"):
            eligible = group[group["support_eligible"] == 1]
            coverage_rows.append({"segment": status, "coverage_pct": percentage(eligible["support_invited"])})
        coverage = pd.DataFrame(coverage_rows).sort_values("coverage_pct")
        fig = px.bar(
            coverage,
            x="coverage_pct",
            y="segment",
            orientation="h",
            range_x=[0, 100],
            color="coverage_pct",
            color_continuous_scale=[[0, "#D8F1EC"], [1, TEAL]],
            labels={"coverage_pct": "Coverage (%)", "segment": ""},
        )
        fig.update_layout(height=390, coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)


def render_discovery(data: dict[str, pd.DataFrame]) -> None:
    insights = data["insights"]
    opportunities = data["opportunities"].copy()

    st.subheader("Evidence synthesis")
    theme = st.multiselect(
        "Filter research themes",
        sorted(insights["theme"].unique()),
        default=sorted(insights["theme"].unique()),
    )
    visible = insights[insights["theme"].isin(theme)]
    st.dataframe(
        visible[["evidence_type", "theme", "insight", "severity", "opportunity"]],
        hide_index=True,
        use_container_width=True,
    )

    st.subheader("RICE opportunity portfolio")
    decision_colours = {"Now": PURPLE, "Next": TEAL, "Later": AMBER, "Not now": RED}
    fig = px.scatter(
        opportunities,
        x="effort",
        y="rice_score",
        size="reach",
        color="decision",
        text="opportunity_id",
        hover_data=["opportunity", "theme", "impact", "confidence", "evidence_summary"],
        color_discrete_map=decision_colours,
        labels={"effort": "Estimated effort", "rice_score": "RICE score"},
    )
    fig.update_traces(textposition="top center")
    fig.update_layout(height=500, legend_title_text="Roadmap decision")
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        opportunities[
            ["opportunity_id", "opportunity", "reach", "impact", "confidence", "effort", "rice_score", "decision"]
        ].sort_values("rice_score", ascending=False),
        hide_index=True,
        use_container_width=True,
    )


def render_experiments(data: dict[str, pd.DataFrame], journeys: pd.DataFrame) -> None:
    experiments = data["experiments"].copy()
    st.subheader("Experiment portfolio")
    status_colours = {"Designed": PURPLE, "Backlog": TEAL, "Discovery": AMBER, "Rejected": RED}
    status_counts = experiments.groupby("status", as_index=False).size()
    fig = px.bar(
        status_counts,
        x="status",
        y="size",
        color="status",
        color_discrete_map=status_colours,
        labels={"size": "Experiments", "status": ""},
    )
    fig.update_layout(height=330, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        experiments[
            ["experiment_id", "product_bet", "hypothesis", "primary_metric", "baseline", "target", "sample_size", "status", "guardrail"]
        ],
        hide_index=True,
        use_container_width=True,
    )

    st.subheader("Guardrail review")
    eligible = journeys[journeys["support_eligible"] == 1]
    coverage_by_mode = eligible.groupby("study_mode")["support_invited"].mean() * 100
    coverage_gap = coverage_by_mode.max() - coverage_by_mode.min() if len(coverage_by_mode) else 0
    opt_out_proxy = 100 - percentage(journeys["consented_data_use"])
    incorrect_route_placeholder = 4.8
    a, b, c = st.columns(3)
    a.metric("Support coverage gap", f"{coverage_gap:.1f}pp", "Monitor")
    b.metric("Data-use non-consent", f"{opt_out_proxy:.1f}%", "Respect by design")
    c.metric("Illustrative wrong-route rate", f"{incorrect_route_placeholder:.1f}%", "Target <5%")

    st.subheader("Responsible-product decisions")
    st.dataframe(
        data["decisions"][["decision_id", "decision", "recommendation", "rationale", "status"]],
        hide_index=True,
        use_container_width=True,
    )


def main() -> None:
    st.set_page_config(page_title="Orbit Product Lab", page_icon="🪐", layout="wide")
    st.markdown(
        """
        <style>
        [data-testid="stMetric"] {border: 1px solid #DFDCEF; padding: 0.8rem; border-radius: 0.7rem;}
        .stCaption {color: #5D6078;}
        </style>
        """,
        unsafe_allow_html=True,
    )
    render_header()
    data = load_data()
    journeys = apply_filters(data["journeys"])
    if journeys.empty:
        st.warning("Select at least one value in each filter to display the synthetic cohort.")
        return

    overview, funnel, cohorts, discovery, experiments = st.tabs(
        ["Outcome overview", "Journey funnel", "Cohorts & segments", "Discovery & priorities", "Experiments & guardrails"]
    )
    with overview:
        render_overview(journeys, data)
    with funnel:
        render_funnel(journeys)
    with cohorts:
        render_cohorts(journeys, data["cohorts"])
    with discovery:
        render_discovery(data)
    with experiments:
        render_experiments(data, journeys)

    st.divider()
    st.caption(
        "Fictional portfolio case study. Synthetic relationships are encoded for demonstration and are not causal findings."
    )


if __name__ == "__main__":
    main()
