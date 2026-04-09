"""
Usage Examples for Enhanced Nifty Analyzer
Demonstrates:
1. Win probability calculations for CE and PE
2. Real-time monitoring for favorable signals
3. Waiting for confirmation when signal is NEUTRAL
"""

from main import NiftyAnalyzer
from analysis.realtime_monitor import SignalWaitMonitor
import time


def example_1_basic_analysis_with_probabilities():
    """Example 1: Run basic analysis and view win probabilities"""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Basic Analysis with Win Probabilities".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    # Access prediction with win probabilities
    prediction = analyzer.results['prediction']
    print(f"\n[SUMMARY]")
    print(f"Prediction: {prediction['Prediction']}")
    print(f"CE Win Probability: {prediction['CE_Win_Probability']:.1f}%")
    print(f"PE Win Probability: {prediction['PE_Win_Probability']:.1f}%")
    print(f"Signal Strength: {prediction['Signal_Strength']:.1f}%")


def example_2_wait_for_signal_if_neutral():
    """Example 2: If signal is NEUTRAL, wait for confirmation"""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Wait for Favorable Signal (if NEUTRAL)".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    prediction = analyzer.results['prediction']
    
    if prediction['Prediction'] == 'NEUTRAL':
        print(f"\n[DETECTED] Signal is NEUTRAL - Starting to wait for favorable conditions...")
        print(f"Current probabilities - CE: {prediction['CE_Win_Probability']:.1f}%, PE: {prediction['PE_Win_Probability']:.1f}%")
        
        # Wait maximum 30 minutes for signal to become favorable
        favorable_signal = analyzer.wait_for_favorable_signal(
            max_minutes=30,  # Wait up to 30 minutes
            check_interval=30  # Check every 30 seconds
        )
        
        if favorable_signal:
            print(f"\n[SUCCESS] Received favorable {favorable_signal['signal_type']} signal!")
            print(f"You can now proceed with the trade setup.")
    else:
        print(f"\n[INFO] Signal is already clear: {prediction['Prediction']}")
        print(f"No need to wait for confirmation.")


def example_3_continuous_monitoring():
    """Example 3: Start continuous monitoring in background"""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Continuous Real-Time Monitoring".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    # Start real-time monitoring
    print(f"\n[STARTING] Continuous real-time market monitoring...")
    print(f"Monitor will check every 60 seconds for signal improvements")
    print(f"Alerts will be displayed when conditions become favorable")
    
    monitor = analyzer.start_realtime_monitor(check_interval=60)
    
    try:
        # Monitor for some time
        print(f"\nMonitoring... (Press Ctrl+C to stop)")
        time.sleep(300)  # Monitor for 5 minutes
        
    except KeyboardInterrupt:
        print(f"\n[STOPPING] Real-time monitor stopped by user")
    finally:
        analyzer.stop_realtime_monitor()
        
        # Display any alerts generated
        alerts = analyzer.get_realtime_alerts()
        if alerts:
            print(f"\n[ALERTS GENERATED] {len(alerts)} favorable signals detected")
            for alert in alerts:
                print(f"  • {alert['timestamp']}: {alert['type']}")


def example_4_single_market_check():
    """Example 4: Check market condition once"""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Single Market Condition Check".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    # Check market once
    alerts = analyzer.check_market_once()
    
    summary = analyzer.get_realtime_summary()
    if summary:
        print(f"\n[CURRENT MARKET STATE]")
        print(f"Spot: ₹{summary['spot']:.2f}")
        print(f"CE Probability: {summary['ce_probability']:.1f}%")
        print(f"PE Probability: {summary['pe_probability']:.1f}%")
        print(f"Signal Strength: {summary['signal_strength']:.1f}%")
        
        if alerts:
            print(f"\n[FAVORABLE CONDITIONS DETECTED]")
            for alert in alerts:
                print(f"  Signal Type: {alert.get('type', 'UNKNOWN')}")
                print(f"  Timestamp: {alert.get('timestamp', 'N/A')}")


def example_5_complete_trading_workflow():
    """Example 5: Complete trading workflow with all features"""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Complete Trading Workflow".center(70))
    print("=" * 70)
    
    # Step 1: Initial analysis
    print("\n[STEP 1] Running initial market analysis...")
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    prediction = analyzer.results['prediction']
    entry_exit = analyzer.results['entry_exit']
    
    ce_prob = prediction['CE_Win_Probability']
    pe_prob = prediction['PE_Win_Probability']
    
    print(f"\nInitial Results:")
    print(f"  Prediction: {prediction['Prediction']}")
    print(f"  CE Probability: {ce_prob:.1f}%")
    print(f"  PE Probability: {pe_prob:.1f}%")
    
    # Step 2: Check if signal is clear
    print(f"\n[STEP 2] Evaluating signal clarity...")
    
    if prediction['Prediction'] == 'NEUTRAL':
        print(f"Signal is NEUTRAL. Recommendations based on probabilities:")
        
        if ce_prob > pe_prob:
            print(f"  CE is MORE favorable ({ce_prob:.1f}% > {pe_prob:.1f}%)")
        else:
            print(f"  PE is MORE favorable ({pe_prob:.1f}% > {ce_prob:.1f}%)")
        
        print(f"\n[OPTION A] Wait for further confirmation")
        print(f"  System can monitor for up to 30 minutes")
        print(f"  Will notify when conditions become clearly favorable")
        
        print(f"\n[OPTION B] Trade based on probability")
        print(f"  Better probability side: {'CE' if ce_prob > pe_prob else 'PE'}")
        print(f"  Use tighter stops due to NEUTRAL signal")
        
        print(f"\n[OPTION C] Continue monitoring in background")
        print(f"  Start real-time monitor for continuous updates")
        
    else:
        print(f"Signal is CLEAR: {prediction['Prediction']}")
        print(f"  Win Probability: {max(ce_prob, pe_prob):.1f}%")
        print(f"  Ready to trade with confidence")
    
    # Step 3: Display trade setup
    print(f"\n[STEP 3] Trade Setup (if trading immediately):")
    print(f"  Entry: ₹{entry_exit['Entry']:.2f}")
    print(f"  Target: ₹{entry_exit['Target']:.2f}")
    print(f"  Stop Loss: ₹{entry_exit['Stop_Loss']:.2f}")
    print(f"  Risk/Reward: 1:{entry_exit['Risk_Reward']:.2f}")
    
    print(f"\n[STEP 4] Report saved")
    analyzer.save_report()


# Run examples
if __name__ == "__main__":
    import sys
    
    print("\n" + "=" * 70)
    print("NIFTY ANALYZER - USAGE EXAMPLES".center(70))
    print("=" * 70)
    print("\nAvailable Examples:")
    print("  1. Basic Analysis with Win Probabilities")
    print("  2. Wait for Favorable Signal (if NEUTRAL)")
    print("  3. Continuous Real-Time Monitoring")
    print("  4. Single Market Condition Check")
    print("  5. Complete Trading Workflow")
    
    # Run all examples or specific one
    if len(sys.argv) > 1:
        example_num = sys.argv[1]
        if example_num == '1':
            example_1_basic_analysis_with_probabilities()
        elif example_num == '2':
            example_2_wait_for_signal_if_neutral()
        elif example_num == '3':
            example_3_continuous_monitoring()
        elif example_num == '4':
            example_4_single_market_check()
        elif example_num == '5':
            example_5_complete_trading_workflow()
        else:
            print(f"Unknown example: {example_num}")
    else:
        # Run example 5 by default (complete workflow)
        example_5_complete_trading_workflow()
