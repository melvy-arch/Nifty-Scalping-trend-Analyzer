"""
=============================================================================
ENHANCED NIFTY ANALYZER - NEW FEATURES DOCUMENTATION
=============================================================================

This document explains the new features added to the Nifty 50 Options Analyzer:
1. Win Probability Calculations for CE and PE trades
2. Real-Time Signal Monitoring with Favorable Condition Alerts
3. Signal Confirmation Waiting System

=============================================================================
1. WIN PROBABILITY CALCULATIONS
=============================================================================

The analyzer now calculates the probability of profitability for both CE (Call)
and PE (Put) trades based on technical signal analysis.

WHAT IT DOES:
  - Analyzes all 6 technical indicators (MACD, RSI, RSI Divergence, Pivot,
    VWAP, ATR)
  - Calculates weighted scores for CE and PE
  - Converts scores to win probabilities (0-100%)
  - Compares CE vs PE probability for optimal choice
  - Provides signal strength metric

HOW TO ACCESS:
  From the analysis output section "4. CE/PE PREDICTION", you'll see:

  [WIN PROBABILITIES]
    CE Win Probability: XX.X%
    PE Win Probability: YY.Y%
    CE vs PE Ratio: 1:Z.ZZ
    ✓ CE is FAVORABLE (XX.X% win probability)  <-- When one is clearly better

INTERPRETATION:
  - CE Win Probability > 65% AND PE < 35%  --> STRONG CE SETUP
  - PE Win Probability > 65% AND CE < 35%  --> STRONG PE SETUP
  - Both around 50% --> NEUTRAL (WAIT FOR CONFIRMATION)
  - One side > 60%  --> FAVORABLE (can trade with normal stops)
  - Both < 50%      --> Neither is favorable (avoid trading)

USAGE IN CODE:
  ```python
  analyzer = NiftyAnalyzer()
  analyzer.run_analysis()
  
  prediction = analyzer.results['prediction']
  ce_prob = prediction['CE_Win_Probability']    # e.g., 75.2%
  pe_prob = prediction['PE_Win_Probability']    # e.g., 24.8%
  strength = prediction['Signal_Strength']      # e.g., 75.2%
  ```

=============================================================================
2. REAL-TIME SIGNAL MONITORING
=============================================================================

When your initial signal is NEUTRAL or weak, the system can now monitor
real-time market data and alert you when conditions become favorable.

FEATURES:
  - Background monitoring every 60 seconds (configurable)
  - Tracks probability improvements
  - Notifies when:
    * CE probability increases by 5%+ and crosses 65%
    * PE probability increases by 5%+ and crosses 65%
    * Strong signal emerges from NEUTRAL state
  - Logs all alerts with timestamps
  - Works continuously until stopped

USAGE - START MONITORING:
  ```python
  analyzer = NiftyAnalyzer()
  analyzer.run_analysis()
  
  # If signal is NEUTRAL, start monitoring
  monitor = analyzer.start_realtime_monitor(check_interval=60)
  # Monitor will run in background and display alerts
  ```

USAGE - STOP MONITORING:
  ```python
  analyzer.stop_realtime_monitor()
  ```

USAGE - GET ALERTS:
  ```python
  alerts = analyzer.get_realtime_alerts()
  for alert in alerts:
      print(f"{alert['timestamp']}: {alert['type']}")
      print(f"  Probability: {alert.get('ce_probability', alert.get('pe_probability')):.1f}%")
  ```

USAGE - SINGLE CHECK:
  ```python
  # Check market once without continuous monitoring
  alerts = analyzer.check_market_once()
  summary = analyzer.get_realtime_summary()
  print(f"Current CE: {summary['ce_probability']:.1f}%")
  print(f"Current PE: {summary['pe_probability']:.1f}%")
  ```

ALERT TYPES:
  - 'CE_FAVORABLE': CE probability improved 5%+ and now ≥ 65%
  - 'PE_FAVORABLE': PE probability improved 5%+ and now ≥ 65%
  - 'STRONG_SIGNAL_EMERGED': Clear CE/PE signal emerged from NEUTRAL

=============================================================================
3. SIGNAL CONFIRMATION WAITING SYSTEM
=============================================================================

When initial analysis shows NEUTRAL prediction, the system can actively
wait and monitor until conditions become favorable.

HOW IT WORKS:
  1. Analyzes current market → gets result (e.g., CE: 45%, PE: 55%, NEUTRAL)
  2. Starts real-time monitoring
  3. Checks every 30 seconds (configurable)
  4. Stops when:
     - CE or PE probability crosses 65% with strong signal → FAVORABLE
     - Time limit reached (default 30 minutes)
  5. Returns favorable signal details when found

USAGE:
  ```python
  analyzer = NiftyAnalyzer()
  analyzer.run_analysis()
  
  prediction = analyzer.results['prediction']
  
  if prediction['Prediction'] == 'NEUTRAL':
      # Wait for favorable signal
      favorable = analyzer.wait_for_favorable_signal(
          max_minutes=30,      # Wait up to 30 min
          check_interval=30    # Check every 30 sec
      )
      
      if favorable:
          print(f"Signal: {favorable['signal_type']}")
          print(f"Probability: {favorable['probability']:.1f}%")
          print(f"Entry: ₹{favorable['entry']:.2f}")
          print(f"Target: ₹{favorable['target']:.2f}")
          print(f"Stop: ₹{favorable['stop_loss']:.2f}")
  else:
      print(f"Clear signal: {prediction['Prediction']}")
  ```

EXAMPLE OUTPUT:
  [CHECKING] Running single market check...
  [Check #1] 2026-04-07 12:20:05
    Spot: ₹22930.40 | CE: 45.0% | PE: 55.0% | Strength: 55.0%
  
  [Check #2] 2026-04-07 12:20:35
    Spot: ₹22932.15 | CE: 48.0% | PE: 52.0% | Strength: 52.0%
  
  [Check #3] 2026-04-07 12:21:05
    Spot: ₹22935.50 | CE: 68.0% | PE: 32.0% | Strength: 68.0%
  
  [✓ FAVORABLE CE SIGNAL FOUND!]
  
  ======================================================================
  FAVORABLE CE SIGNAL DETECTED
  ======================================================================
  Probability: 68.0%
  Signal Strength: 68.0%
  Spot Price: ₹22935.50
  
  Setup:
    Entry: ₹22935.50
    Target: ₹22950.00
    Stop Loss: ₹22920.00
    Risk/Reward: 1:2.33
  ======================================================================

=============================================================================
4. COMPLETE WORKFLOW EXAMPLE
=============================================================================

Here's how to use all features together:

```python
from main import NiftyAnalyzer

# Step 1: Initial analysis
analyzer = NiftyAnalyzer(force_refresh=False)
analyzer.run_analysis()

prediction = analyzer.results['prediction']
ce_prob = prediction['CE_Win_Probability']
pe_prob = prediction['PE_Win_Probability']

# Step 2: Evaluate signal
print(f"Initial: CE {ce_prob:.1f}% vs PE {pe_prob:.1f}%")

if prediction['Prediction'] == 'NEUTRAL':
    print("Signal is NEUTRAL. Options:")
    print("  A) Trade the higher probability side with tighter stops")
    print("  B) Wait for confirmation")
    
    # Option B: Wait for confirmation
    favorable = analyzer.wait_for_favorable_signal(
        max_minutes=30,
        check_interval=30
    )
    
    if favorable:
        print(f"✓ Found favorable {favorable['signal_type']}")
        print(f"  Win Probability: {favorable['probability']:.1f}%")
        # Now place trade
    else:
        print("No favorable signal within 30 minutes")
else:
    print(f"✓ Clear {prediction['Prediction']} signal")
    print(f"  Win Probability: {max(ce_prob, pe_prob):.1f}%")
    # Place trade immediately
```

=============================================================================
5. REAL-TIME DATA SOURCE
=============================================================================

The monitoring system uses:
  - yfinance: For real-time NIFTY 50 prices
  - DataFetcher: For technical indicator calculations
  - NewsSentimentAnalyzer: For high-impact news alerts

DATA FRESHNESS:
  - Real-time checks: Every 60 seconds (configurable)
  - Uses live market data, not cached
  - Automatic refresh ensures latest signals

NEWS INTEGRATION:
  - Monitors for high-impact events
  - Considers global market sentiment
  - Alerts on significant news releases

=============================================================================
6. CONFIGURATION
=============================================================================

To customize thresholds in config.py:

```python
# Set probability thresholds (default: 65%)
ce_prob_threshold = 65.0  # Alert when CE crosses this
pe_prob_threshold = 65.0  # Alert when PE crosses this

# Signal strength threshold (default: 70%)
signal_strength_threshold = 70.0

# Monitoring intervals
check_interval = 60  # Check every 60 seconds
max_wait_minutes = 30  # Maximum wait time

# In SCALPING_CONFIG
cache_duration = 300  # Refresh data every 5 minutes
```

=============================================================================
7. COMMON SCENARIOS
=============================================================================

SCENARIO 1: Clear CE Signal
  Prediction: CE (75% confidence)
  CE Probability: 78.5%
  PE Probability: 21.5%
  → ACTION: Trade CE with normal stops (RR 1:2)

SCENARIO 2: Clear PE Signal
  Prediction: PE (72% confidence)
  CE Probability: 28.0%
  PE Probability: 72.0%
  → ACTION: Trade PE with normal stops (RR 1:2)

SCENARIO 3: Weak CE (Not Yet Favorable)
  Prediction: CE (55% confidence)
  CE Probability: 58.0%
  PE Probability: 42.0%
  → ACTION: WAIT - start monitoring
  → When CE prob reaches 65%+ → TRADE

SCENARIO 4: Even Split (NEUTRAL)
  Prediction: NEUTRAL (50% confidence)
  CE Probability: 50.5%
  PE Probability: 49.5%
  → ACTION: WAIT - don't trade yet
  → Monitor for one side to become clear
  → Trade when one side reaches 70%+

SCENARIO 5: Very Weak Both Sides
  Prediction: NEUTRAL
  CE Probability: 42.0%
  PE Probability: 58.0%
  Signal Strength: 30.0%
  → ACTION: SKIP - poor setup
  → Too much uncertainty
  → Wait for better market condition

=============================================================================
8. TIPS & BEST PRACTICES
=============================================================================

✓ WHEN TO USE WAIT_FOR_SIGNAL:
  - Initial analysis shows NEUTRAL or weak signal
  - Morning market analysis (might take 30 min to setup)
  - Before major economic events
  - When probability is close (e.g., 52% vs 48%)

✗ WHEN NOT TO WAIT:
  - Signal is already clear (CE/PE >70%)
  - Less than 2 hours until market close
  - During high-volatility periods (use tighter stops instead)
  - After failed trades (switch markets)

✓ BEST PRACTICE CHECKLIST:
  1. Run initial analysis
  2. Check win probabilities for both CE and PE
  3. If one side is clearly favorable (>70%), trade it
  4. If NEUTRAL, decide: WAIT or TRADE HIGH PROBABILITY SIDE
  5. If waiting, use max_minutes=30 and check_interval=30
  6. Set tighter stops than normal when signal is weak
  7. Exit if signal reverses during trade
  8. Review results to calibrate thresholds

✓ RISK MANAGEMENT:
  - Use stop losses at suggested levels
  - Respect risk/reward ratio minimum 1:1.5
  - Reduce position size when probability < 65%
  - Use ultra-tight targets when time to expiry < 4 hours

=============================================================================
9. TROUBLESHOOTING
=============================================================================

Q: Why is my PE probability showing NaN?
A: Insufficient data for one signal type. Usually happens in quiet markets.
   Solution: Run analysis at different time or with more data.

Q: Monitor is checking but alerts not appearing?
A: Thresholds might be too high or market is quiet.
   Try lowering ce_prob_threshold from 65% to 60%

Q: Wait_for_signal times out after 30 minutes
A: No favorable signal emerged within time limit.
   Options: Increase max_minutes or trade the higher probability side

Q: Getting different probabilities on second check
A: Market conditions changed. This is normal and expected.
   The system reflects real-time market dynamics.

Q: Can I modify the thresholds?
A: Yes! Edit RealTimeMonitor.__init__() to adjust thresholds:
   ```python
   self.ce_prob_threshold = 60.0  # Lower for more alerts
   ```

=============================================================================
10. COMPLETE API REFERENCE
=============================================================================

NiftyAnalyzer Methods:
  - run_analysis()                    # Main analysis workflow
  - wait_for_favorable_signal()       # Wait for NEUTRAL to become favorable
  - start_realtime_monitor()          # Start background monitoring
  - stop_realtime_monitor()           # Stop monitoring
  - get_realtime_alerts()             # Get all alerts
  - get_realtime_summary()            # Get current signal summary
  - check_market_once()               # Single market check
  - save_report()                     # Save analysis to JSON

Direct Access to Results:
  - analyzer.results['prediction']                # Full prediction data
  - analyzer.results['prediction']['CE_Win_Probability']
  - analyzer.results['prediction']['PE_Win_Probability']
  - analyzer.results['prediction']['Signal_Strength']
  - analyzer.results['entry_exit']                # Entry/exit levels

=============================================================================

For questions or issues, refer to the example files in examples_usage.py
"""
