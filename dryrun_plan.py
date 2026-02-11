#!/usr/bin/env python3
import sys
sys.path.append('app')
from utils import ensure_setup, generate_adjustment_plan, CSV_PATH

if __name__ == '__main__':
    print('🔍 Running dry-run plan generation...')
    df, models = ensure_setup()
    desired = '06:00'
    plan_result = generate_adjustment_plan(models, desired_time=desired, csv_path=CSV_PATH, max_days=14, sleep_time_guess='00:30', deterministic=True, deterministic_step=2, large_gap_hours=3)
    print('\nPredicted current:', plan_result.get('predicted_current'))
    print('Usual wake minutes:', plan_result.get('usual_wake_minutes'))
    print('\nPlan:')
    for p in plan_result.get('plan', []):
        if p.get('adjusted'):
            print(f"- {p['date']}: {p['adjusted']} (delta {p['delta']}m)")
        else:
            print(f"- {p['date']}: no change (weekend)")
    print('\nDone.')
