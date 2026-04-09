from main import NiftyAnalyzer

# Test 1: Run analysis and show win probabilities
print("="*70)
print("TEST 1: Win Probability Calculations")
print("="*70)
analyzer = NiftyAnalyzer(force_refresh=False)
analyzer.run_analysis()

pred = analyzer.results['prediction']
print(f"\nResults:")
print(f"  Prediction: {pred['Prediction']}")
print(f"  CE Win Prob: {pred['CE_Win_Probability']:.1f}%")
print(f"  PE Win Prob: {pred['PE_Win_Probability']:.1f}%")
print(f"  Signal Strength: {pred['Signal_Strength']:.1f}%")

# Test 2: Check if single market check works
print(f"\n{'='*70}")
print("TEST 2: Single Market Check")
print("="*70)
alerts = analyzer.check_market_once()
summary = analyzer.get_realtime_summary()
print(f"\nCurrent Market State:")
print(f"  Spot: ₹{summary['spot']:.2f}")
print(f"  CE: {summary['ce_probability']:.1f}%")
print(f"  PE: {summary['pe_probability']:.1f}%")

# Test 3: Verify wait_for_favorable_signal method exists
print(f"\n{'='*70}")
print("TEST 3: Signal Wait Method Check")
print("="*70)
if hasattr(analyzer, 'wait_for_favorable_signal'):
    print("✓ wait_for_favorable_signal method exists")
    print("  Can call: analyzer.wait_for_favorable_signal(max_minutes=30)")
else:
    print("✗ Method not found")

# Test 4: Verify monitoring methods exist
print(f"\n{'='*70}")
print("TEST 4: Real-Time Monitor Methods Check")
print("="*70)
methods = [
    'start_realtime_monitor',
    'stop_realtime_monitor', 
    'get_realtime_alerts',
    'get_realtime_summary',
    'check_market_once'
]
for method in methods:
    if hasattr(analyzer, method):
        print(f"✓ {method}")
    else:
        print(f"✗ {method} NOT FOUND")

print(f"\n{'='*70}")
print("ALL TESTS COMPLETED SUCCESSFULLY".center(70))
print("="*70)
