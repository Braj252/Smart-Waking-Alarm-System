#!/usr/bin/env python3
"""CLI wrapper to generate (and optionally apply) an adjustment plan.

Usage examples:
  # Dry-run (no CSV writes)
  python run_adjust_plan_cli.py --desired 06:00 --sleep-guess 00:30

  # Apply plan to CSV
  python run_adjust_plan_cli.py --desired 06:00 --sleep-guess 00:30 --apply

"""
import sys
import argparse
import json

sys.path.append('app')
from utils import ensure_setup, ask_and_adjust_schedule, CSV_PATH


def parse_args():
    p = argparse.ArgumentParser(description='Generate and optionally apply a wake-up adjustment plan')
    p.add_argument('--desired', required=True, help='Desired start time in HH:MM')
    p.add_argument('--sleep-guess', default=None, help='Typical sleep time (HH:MM) used to compute current prediction when CSV lacks data')
    p.add_argument('--deterministic', action='store_true', help='Use deterministic small-step instead of random 2/3 minute choices')
    p.add_argument('--deterministic-step', type=int, default=2, choices=[2,3], help='Small-step size when deterministic is enabled')
    p.add_argument('--large-gap-hours', type=int, default=3, help='Hours threshold to consider a large gap (5-minute decrements)')
    p.add_argument('--apply', action='store_true', help='If set, write adjustments to CSV; otherwise dry-run')
    p.add_argument('--csv', default=CSV_PATH, help='Path to the CSV file')
    return p.parse_args()


if __name__ == '__main__':
    args = parse_args()

    print('🔍 Initializing...')
    df, models = ensure_setup()

    print('🧭 Generating plan (non-interactive)...')
    result = ask_and_adjust_schedule(
        models,
        csv_path=args.csv,
        apply_changes=args.apply,
        deterministic=args.deterministic,
        deterministic_step=args.deterministic_step,
        large_gap_hours=args.large_gap_hours,
        desired_time=args.desired,
        sleep_time_guess=args.sleep_guess,
        interactive=False,
    )

    # Print plan JSON for easy parsing
    print(json.dumps(result, indent=2))
