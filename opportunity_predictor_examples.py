"""
Real-Time Entry Opportunity Predictor - Python Examples
Shows how to access opportunity data programmatically
"""

from main import NiftyAnalyzer


def example_1_auto_opportunty_detection():
    """
    Example 1: Automatic opportunity detection (simplest usage)
    Just run analysis, opportunities are detected automatically!
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Automatic Opportunity Detection".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    # Access opportunity data
    opportunities = analyzer.results.get('opportunities', {})
    
    print(f"\n[RESULT]")
    print(f"Total opportunitiesFound: {opportunities.get('summary', {}).get('total_opportunities', 0)}")
    print(f"Best Opportunity: {opportunities.get('summary', {}).get('best_opportunity', {}).get('type', 'None')}")
    print(f"Recommended Action: {opportunities.get('summary', {}).get('action', 'WAIT')}")


def example_2_filter_high_confidence_opportunities():
    """
    Example 2: Filter opportunities by confidence level
    Get only high-confidence setups
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 2: High-Confidence Opportunities Only".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    opportunities = analyzer.results.get('opportunities', {})
    opps_list = opportunities.get('opportunities', [])
    
    # Filter for score >= 80%
    high_conf = [o for o in opps_list if o.get('score', 0) >= 80]
    
    print(f"\n[HIGH-CONFIDENCE OPPORTUNITIES (Score ≥ 80)]")
    print(f"Found: {len(high_conf)}")
    
    for opp in high_conf:
        print(f"\n  • {opp.get('type', 'Unknown')}")
        print(f"    Score: {opp.get('score', 0):.1f}/100")
        print(f"    Signal: {opp.get('signal', 'N/A')}")
        print(f"    Confidence: {opp.get('confidence', 0):.1f}%")
        print(f"    Description: {opp.get('description', 'N/A')}")


def example_3_volume_analysis_only():
    """
    Example 3: Access just the volume analysis
    Check for volume spikes or dips
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Volume Analysis".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    opportunities = analyzer.results.get('opportunities', {})
    volume = opportunities.get('volume_signals', {})
    
    print(f"\n[VOLUME ANALYSIS]")
    print(f"Current Volume: {volume.get('current_volume', 0):,.0f}")
    print(f"Average Volume: {volume.get('avg_volume', 0):,.0f}")
    print(f"Volume Ratio: {volume.get('volume_ratio', 0):.2f}")
    print(f"Status: {volume.get('volume_quality', 'NORMAL')}")
    
    if volume.get('spike_detected'):
        print(f"\n✓ VOLUME SPIKE DETECTED!")
        print(f"  Spike Strength: {volume.get('spike_strength', 0):.1f}%")
        print(f"  Opportunity: {volume.get('opportunity', 'Unknown')}")
    
    if volume.get('dip_detected'):
        print(f"\n✓ VOLUME DIP DETECTED!")
        print(f"  Dip Strength: {volume.get('dip_strength', 0):.1f}%")
        print(f"  Opportunity: ACCUMULATION")


def example_4_news_impact_check():
    """
    Example 4: Check news impact on NIFTY
    See if any high-impact events are affecting the market
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 4: News & Events Impact".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    opportunities = analyzer.results.get('opportunities', {})
    news = opportunities.get('news_signals', {})
    
    print(f"\n[NEWS IMPACT CHECK]")
    print(f"Impact Level: {news.get('impact_level', 'LOW')}")
    print(f"Affecting NIFTY: {'YES' if news.get('affecting_nifty') else 'NO'}")
    print(f"Recommendation: {news.get('recommendation', 'HOLD')}")
    print(f"Details: {news.get('details', 'No events')}")
    print(f"Reason: {news.get('reason', 'N/A')}")
    
    if news.get('affecting_nifty'):
        print(f"\n⚠️  HIGH-IMPACT EVENT DETECTED!")
        print(f"   Adjust position sizing and stops accordingly")


def example_5_technical_strength_check():
    """
    Example 5: Check overall technical indicator alignment
    See if technicals are giving strong or weak signals
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Technical Signal Strength".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    opportunities = analyzer.results.get('opportunities', {})
    tech = opportunities.get('technical_signals', {})
    
    strength = tech.get('overall_strength', 0)
    
    print(f"\n[TECHNICAL SIGNAL ALIGNMENT]")
    print(f"Overall Strength: {strength:.1f}%")
    
    if strength >= 80:
        print(f"Status: ✓ VERY STRONG - High confidence")
    elif strength >= 60:
        print(f"Status: ✓ GOOD - Proceed with confidence")
    elif strength >= 50:
        print(f"Status: ⚠ MIXED - Use caution")
    else:
        print(f"Status: ✗ WEAK - Consider skipping")
    
    # Individual signals
    print(f"\n[BREAKDOWN]")
    if tech.get('rsi_signal'):
        rsi = tech['rsi_signal']
        print(f"  RSI: {rsi['signal']} ({rsi['reason']})")
    
    if tech.get('macd_signal'):
        macd = tech['macd_signal']
        print(f"  MACD: {macd['signal']} ({macd['reason']})")
    
    if tech.get('vwap_signal'):
        vwap = tech['vwap_signal']
        print(f"  VWAP: {vwap['signal']} ({vwap['reason']})")
    
    if tech.get('ma_crossover'):
        ma = tech['ma_crossover']
        print(f"  EMA: {ma['signal']} ({ma['reason']})")


def example_6_open_interest_strategy():
    """
    Example 6: Use OI signals for directional bias
    Combine OI structure with technicals for better entries
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 6: Open Interest Strategy".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    opportunities = analyzer.results.get('opportunities', {})
    oi = opportunities.get('oi_signals', {})
    
    print(f"\n[OPEN INTEREST STRUCTURE]")
    print(f"OI Ratio (Call/Put): {oi.get('oi_ratio', 0):.2f}")
    print(f"Signal: {oi.get('signal', 'NEUTRAL')}")
    print(f"Interpretation: {oi.get('interpretation', 'Balanced')}")
    
    # Strategy
    ratio = oi.get('oi_ratio', 0)
    signal = oi.get('signal', 'NEUTRAL')
    
    print(f"\n[STRATEGY]")
    if ratio > 1.5:
        print(f"✓ High Calls = Bullish Structure")
        print(f"  → Look for CE setups with bullish technicals")
        print(f"  → Upside has institutional support")
    elif ratio < 0.67:
        print(f"✓ High Puts = Bearish Structure")
        print(f"  → Look for PE setups with bearish technicals")
        print(f"  → Downside has institutional support")
    else:
        print(f"✓ Balanced = Neutral Structure")
        print(f"  → Rely on technical signals")
        print(f"  → No directional OI bias")


def example_7_best_opportunity_assessment():
    """
    Example 7: Detailed assessment of the best opportunity
    Complete information for decision-making
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 7: Best Opportunity Assessment".center(70))
    print("=" * 70)
    
    analyzer = NiftyAnalyzer(force_refresh=False)
    analyzer.run_analysis()
    
    opportunities = analyzer.results.get('opportunities', {})
    summary = opportunities.get('summary', {})
    best = summary.get('best_opportunity', {})
    
    if best:
        print(f"\n[BEST OPPORTUNITY FOUND]")
        print(f"Type: {best.get('type', 'N/A')}")
        print(f"Description: {best.get('description', 'N/A')}")
        print(f"Score: {best.get('score', 0):.1f}/100")
        print(f"Signal: {best.get('signal', 'N/A')}")
        print(f"Confidence: {best.get('confidence', 0):.1f}%")
        
        score = best.get('score', 0)
        print(f"\n[ASSESSMENT]")
        if score >= 80:
            print(f"✓ EXCELLENT - Trade with confidence")
            print(f"  Entry: Market order")
            print(f"  Position Size: Full")
            print(f"  Stops: Normal ±0.5%")
            print(f"  Target: 1.0-2.0%")
        elif score >= 70:
            print(f"✓ GOOD - Favorable setup")
            print(f"  Entry: Limit order")
            print(f"  Position Size: 75%")
            print(f"  Stops: Tight ±0.35%")
            print(f"  Target: 0.75-1.5%")
        elif score >= 60:
            print(f"⚠ MODERATE - Be cautious")
            print(f"  Entry: Limit order + Wait confirmation")
            print(f"  Position Size: 50%")
            print(f"  Stops: Very tight ±0.25%")
            print(f"  Target: 0.5-1.0%")
        else:
            print(f"✗ POOR - Skip this opportunity")
    else:
        print(f"\n✗ No strong opportunities detected")
        print(f"Recommended Action: WAIT for better setup")


def example_8_continuous_monitoring():
    """
    Example 8: Continuous monitoring approach
    Re-run analysis periodically to catch new opportunities
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 8: Continuous Monitoring").center(70))
    print("=" * 70)
    
    import time
    
    print(f"\nThis example shows how to monitor in a loop:")
    print(f"""
    import time
    from main import NiftyAnalyzer
    
    # Monitor every 5 minutes
    for i in range(0, 60, 5):  # Run for 60 minutes, check every 5 min
        analyzer = NiftyAnalyzer(force_refresh=True)  # Force fresh data
        analyzer.run_analysis()
        
        opps = analyzer.results.get('opportunities', {})
        best = opps.get('summary', {}).get('best_opportunity', {})
        
        if best and best.get('score', 0) >= 80:
            print(f"\\n✓ HIGH CONFIDENCE OPPORTUNITY DETECTED!")
            print(f"  Type: {best['type']}")
            print(f"  Score: {best['score']:.1f}")
            break  # Exit when opportunity found
        
        print(f"  Checking at {datetime.now()}: No great opportunities yet")
        time.sleep(300)  # Wait 5 minutes
    """)
    
    print(f"\nNote: force_refresh=True fetches fresh data from yfinance")
    print(f"This will catch new opportunities as they emerge!")


# Run examples
if __name__ == "__main__":
    import sys
    
    print("\n" + "=" * 70)
    print("OPPORTUNITY PREDICTOR - PYTHON USAGE EXAMPLES".center(70))
    print("=" * 70)
    print("\nAvailable Examples:")
    print("  1. Automatic Opportunity Detection")
    print("  2. High-Confidence Opportunities Only")
    print("  3. Volume Analysis")
    print("  4. News & Events Impact")
    print("  5. Technical Strength Check")
    print("  6. Open Interest Strategy")
    print("  7. Best Opportunity Assessment")
    print("  8. Continuous Monitoring")
    
    if len(sys.argv) > 1:
        ex_num = sys.argv[1]
        if ex_num == '1':
            example_1_auto_opportunty_detection()
        elif ex_num == '2':
            example_2_filter_high_confidence_opportunities()
        elif ex_num == '3':
            example_3_volume_analysis_only()
        elif ex_num == '4':
            example_4_news_impact_check()
        elif ex_num == '5':
            example_5_technical_strength_check()
        elif ex_num == '6':
            example_6_open_interest_strategy()
        elif ex_num == '7':
            example_7_best_opportunity_assessment()
        elif ex_num == '8':
            example_8_continuous_monitoring()
        else:
            print(f"Unknown example: {ex_num}")
    else:
        # Run example 7 by default
        example_7_best_opportunity_assessment()
