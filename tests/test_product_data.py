import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class ProductDataTests(unittest.TestCase):
    def test_journey_dataset_is_synthetic_and_unique(self) -> None:
        rows = read_csv("student_journeys.csv")
        identifiers = [row["student_id"] for row in rows]
        self.assertEqual(len(rows), 1_500)
        self.assertEqual(len(set(identifiers)), 1_500)
        self.assertTrue(all(identifier.startswith("SYN-") for identifier in identifiers))

    def test_dataset_excludes_direct_identifiers(self) -> None:
        columns = set(read_csv("student_journeys.csv")[0])
        forbidden = {"name", "email", "phone", "address", "date_of_birth", "student_number"}
        self.assertTrue(columns.isdisjoint(forbidden))

    def test_binary_product_events_are_valid(self) -> None:
        binary_fields = {
            "onboarding_complete",
            "key_task_complete",
            "week_4_active",
            "help_viewed",
            "help_request",
            "consented_data_use",
            "support_eligible",
            "support_invited",
            "support_accepted",
            "support_action_completed",
            "continued_first_term",
        }
        for row in read_csv("student_journeys.csv"):
            for field in binary_fields:
                self.assertIn(row[field], {"0", "1"}, f"{row['student_id']}:{field}")

    def test_support_funnel_and_consent_controls_hold(self) -> None:
        rows = read_csv("student_journeys.csv")
        for row in rows:
            eligible = int(row["support_eligible"])
            invited = int(row["support_invited"])
            accepted = int(row["support_accepted"])
            completed = int(row["support_action_completed"])
            consented = int(row["consented_data_use"])
            self.assertLessEqual(invited, eligible)
            self.assertLessEqual(accepted, invited)
            self.assertLessEqual(completed, accepted)
            if not consented:
                self.assertEqual(invited, 0)

    def test_rice_scores_reconcile(self) -> None:
        for row in read_csv("opportunities.csv"):
            expected = (
                int(row["reach"])
                * int(row["impact"])
                * float(row["confidence"])
                / int(row["effort"])
            )
            self.assertAlmostEqual(float(row["rice_score"]), expected, places=1)

    def test_high_stakes_prediction_is_not_in_roadmap(self) -> None:
        opportunities = read_csv("opportunities.csv")
        predictive = next(row for row in opportunities if row["opportunity_id"] == "OP-07")
        self.assertEqual(predictive["decision"], "Not now")
        experiment = next(row for row in read_csv("experiments.csv") if row["experiment_id"] == "EXP-06")
        self.assertEqual(experiment["status"], "Rejected")
        self.assertEqual(int(experiment["sample_size"]), 0)

    def test_event_names_are_unique_and_classified(self) -> None:
        events = read_csv("event_taxonomy.csv")
        names = [row["event_name"] for row in events]
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue(all(row["data_classification"] for row in events))

    def test_core_product_documents_are_present(self) -> None:
        expected = {f"{index:02d}-{name}.md" for index, name in enumerate([
            "case-context",
            "research-plan",
            "synthetic-research-synthesis",
            "jtbd-and-proto-personas",
            "opportunity-solution-tree",
            "product-strategy",
            "prd",
            "metrics-and-event-taxonomy",
            "prioritisation-and-roadmap",
            "experimentation-plan",
            "go-to-market-and-adoption",
            "privacy-fairness-accessibility",
        ])}
        actual = {path.name for path in (ROOT / "docs").glob("*.md")}
        self.assertTrue(expected.issubset(actual))


if __name__ == "__main__":
    unittest.main()
