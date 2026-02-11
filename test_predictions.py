#!/usr/bin/env python3
import sys
sys.path.append('app')

from utils import ensure_setup, predict_wakeup

def test_predictions():
    print("🔄 Loading models...")
    df, models = ensure_setup()
    
    # Test different sleep times
    test_times = ["22:00", "23:00", "23:30", "00:00", "01:00"]
    
    print("\n📊 Testing Smart Alarm Predictions:")
    print("-" * 40)
    
    for sleep_time in test_times:
        result = predict_wakeup(models, sleep_time)
        print(f"Sleep: {sleep_time} → Wake: {result['pred_meta_hhmm']}")
    
    print("\n✅ All predictions working!")

if __name__ == "__main__":
    test_predictions()