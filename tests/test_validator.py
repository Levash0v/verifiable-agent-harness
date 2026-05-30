import copy
import unittest

from agent_harness.validator import ValidationError, validate_feature_list


def valid_data():
    return {
        "schema_version": "agent-harness/v1",
        "project": "demo",
        "features": [
            {
                "id": "f1",
                "title": "Feature 1",
                "priority": "high",
                "status": "todo",
                "passes": False,
                "verification": [],
            }
        ],
    }


class ValidatorTests(unittest.TestCase):
    def test_valid_feature_list(self):
        self.assertEqual(validate_feature_list(valid_data()), [])

    def test_done_requires_passes_and_verification(self):
        data = valid_data()
        data["features"][0]["status"] = "done"
        with self.assertRaises(ValidationError):
            validate_feature_list(data)
        data["features"][0]["passes"] = True
        data["features"][0]["verification"] = ["python -m unittest"]
        self.assertEqual(validate_feature_list(data), [])

    def test_duplicate_ids_fail(self):
        data = valid_data()
        data["features"].append(copy.deepcopy(data["features"][0]))
        with self.assertRaises(ValidationError):
            validate_feature_list(data)

    def test_multiple_in_progress_warns(self):
        data = valid_data()
        data["features"][0]["status"] = "in_progress"
        second = copy.deepcopy(data["features"][0])
        second["id"] = "f2"
        data["features"].append(second)
        self.assertEqual(
            validate_feature_list(data),
            ["2 features are in_progress; prefer one active feature per agent session"],
        )


if __name__ == "__main__":
    unittest.main()
