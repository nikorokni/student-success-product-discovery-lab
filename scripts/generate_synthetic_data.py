"""Generate deterministic fictional student-journey data for the Orbit case study."""

import csv
import random
from pathlib import Path


SEED = 20260815
ROWS = 1_500
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "student_journeys.csv"


def bounded_probability(value: float) -> float:
    return max(0.03, min(0.97, value))


def bernoulli(probability: float) -> int:
    return int(random.random() < bounded_probability(probability))


def build_record(index: int) -> dict[str, object]:
    school = random.choices(
        ["Business", "Computing", "Engineering", "Health", "Social Sciences"],
        weights=[22, 24, 18, 20, 16],
    )[0]
    study_mode = random.choices(["Full-time", "Part-time"], weights=[82, 18])[0]
    commuter = random.choices(["Commuter", "Residential"], weights=[67, 33])[0]
    entry_route = random.choices(
        ["Undergraduate", "Postgraduate", "Foundation"], weights=[68, 24, 8]
    )[0]

    onboarding_probability = 0.86
    if study_mode == "Part-time":
        onboarding_probability -= 0.07
    if commuter == "Commuter":
        onboarding_probability -= 0.03
    onboarding_complete = bernoulli(onboarding_probability)

    week_1_logins = max(
        0,
        min(
            18,
            round(random.gammavariate(2.4, 2.1) + 2.5 * onboarding_complete),
        ),
    )
    key_task_probability = 0.38 + 0.05 * min(week_1_logins, 8) + 0.12 * onboarding_complete
    key_task_complete = bernoulli(key_task_probability)
    week_4_probability = (
        0.38
        + 0.22 * onboarding_complete
        + 0.22 * key_task_complete
        + 0.02 * min(week_1_logins, 8)
        - (0.05 if study_mode == "Part-time" else 0)
    )
    week_4_active = bernoulli(week_4_probability)

    help_view_probability = (
        0.18
        + 0.16 * (1 - onboarding_complete)
        + 0.13 * (1 - key_task_complete)
        + 0.08 * (1 - week_4_active)
    )
    help_viewed = bernoulli(help_view_probability)
    help_request = bernoulli(0.12 + 0.30 * help_viewed + 0.08 * (1 - week_4_active))

    signals = sum(
        [
            1 - onboarding_complete,
            int(week_1_logins < 3),
            1 - key_task_complete,
            1 - week_4_active,
        ]
    )
    consented_data_use = bernoulli(0.92)
    support_eligible = int(signals >= 2 or help_request == 1)
    support_invited = bernoulli(0.84) if support_eligible and consented_data_use else 0
    support_accepted = bernoulli(0.58 + 0.14 * help_request) if support_invited else 0
    support_action_completed = bernoulli(0.81) if support_accepted else 0
    response_hours = (
        round(max(1.0, random.lognormvariate(2.8, 0.55)), 1)
        if support_accepted
        else ""
    )

    continuation_probability = (
        0.67
        + 0.07 * onboarding_complete
        + 0.11 * key_task_complete
        + 0.10 * week_4_active
        + 0.06 * support_action_completed
        - (0.04 if study_mode == "Part-time" else 0)
        - (0.02 if commuter == "Commuter" else 0)
    )
    continued = bernoulli(continuation_probability)

    return {
        "student_id": f"SYN-{index:04d}",
        "school": school,
        "study_mode": study_mode,
        "commuter_status": commuter,
        "entry_route": entry_route,
        "onboarding_complete": onboarding_complete,
        "week_1_logins": week_1_logins,
        "key_task_complete": key_task_complete,
        "week_4_active": week_4_active,
        "help_viewed": help_viewed,
        "help_request": help_request,
        "disengagement_signal_count": signals,
        "consented_data_use": consented_data_use,
        "support_eligible": support_eligible,
        "support_invited": support_invited,
        "support_accepted": support_accepted,
        "support_action_completed": support_action_completed,
        "response_hours": response_hours,
        "continued_first_term": continued,
    }


def main() -> None:
    random.seed(SEED)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    records = [build_record(index) for index in range(1, ROWS + 1)]
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print(f"Wrote {len(records)} deterministic synthetic rows to {OUTPUT}")


if __name__ == "__main__":
    main()
