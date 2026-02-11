#!/usr/bin/env python3
import sys
sys.path.append('app')

from utils import ensure_setup, generate_adjustment_plan, validate_time_format


def test_adjustment_plan():
    print("🔍 Loading models for plan generation...")
    df, models = ensure_setup()

    desired = "06:00"
    # Provide a sleep_time_guess to avoid relying on CSV contents
    # Use deterministic=True and deterministic_step=3 for this test
    plan_result = generate_adjustment_plan(models, desired_time=desired, sleep_time_guess="00:30", deterministic=True, deterministic_step=3, large_gap_hours=3)

    assert isinstance(plan_result, dict)
    assert "plan" in plan_result
    assert "predicted_current" in plan_result
    assert "usual_wake_minutes" in plan_result

    plan = plan_result["plan"]
    assert isinstance(plan, list)
    assert len(plan) > 0

    # Validate structure and time formats
    for entry in plan:
        assert "date" in entry
        # weekend entries have adjusted == None
        if entry.get("adjusted") is None:
            assert entry.get("reason") == "weekend"
        else:
            assert validate_time_format(entry["adjusted"]) is True

    print("✅ generate_adjustment_plan structure and time formats look good.")


if __name__ == "__main__":
    test_adjustment_plan()
    print("All tests passed.")
