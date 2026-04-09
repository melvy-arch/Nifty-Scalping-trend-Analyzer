"""
Quick Start Guide for Nifty 50 Options Analyzer
"""

# 1. INSTALLATION
# ===============
# cd "nifty_options_analyzer"
# pip install -r requirements.txt

# 2. RUNNING THE ANALYZER
# =======================
# python main.py

# 3. PROJECT STRUCTURE
# ====================
# nifty_options_analyzer/
# ├── main.py                 # Main executable
# ├── config.py              # Configuration settings
# ├── requirements.txt       # Dependencies
# ├── data/
# │   ├── data_fetcher.py   # Fetch market data from Yahoo Finance
# │   └── cache/            # Cached data
# ├── indicators/
# │   └── technical_indicators.py  # MACD, RSI, ATR, VWAP, Pivot, etc.
# ├── analysis/
# │   ├── sentiment_analyzer.py    # Overall market sentiment
# │   └── strike_selector.py       # Best options strikes
# ├── models/
# │   └── predictor.py             # CE/PE prediction model
# └── output/
#     ├── plots/                   # Saved charts
#     ├── csv/                     # Exported data
#     └── nifty_analysis_*.json    # JSON reports

# 4. KEY FEATURES
# ================

# A. TECHNICAL INDICATORS CALCULATED:
#    • RSI (Relative Strength Index) - Overbought/Oversold
#    • MACD - Trend momentum and crossovers
#    • ATR - Volatility and trailing stops
#    • VWAP - Volume-weighted average price
#    • Pivot Points - Support/Resistance levels
#    • Central Pivot Point - Camarilla method
#    • EMA - Short & Long term trends
#    • SMA - Simple moving averages
#    • Bollinger Bands - Price bands

# B. MARKET SENTIMENT ANALYSIS:
#    • Combines 5+ indicators with weighted scoring
#    • Returns: Bullish/Bearish/Neutral with confidence
#    • Displays sentiment on 0-100 scale

# C. STRIKE SELECTION:
#    • Identifies ATM (At-The-Money) strikes
#    • Ranks best CE (Call) and PE (Put) strikes
#    • Suggests strangle/straddle setups
#    • Based on volatility and support/resistance

# D. CE/PE PREDICTION:
#    • Multi-signal confirmation system
#    • MACD crossovers, RSI extremes, VWAP crossings
#    • Divergence detection
#    • Entry/Exit levels with Risk/Reward ratios

# 5. USAGE EXAMPLES
# =================

# Example 1: Basic Analysis
# -------------------------
# from main import NiftyAnalyzer
# 
# analyzer = NiftyAnalyzer()
# analyzer.run_analysis()
# analyzer.save_report()


# Example 2: Use Individual Modules
# ----------------------------------
# from data.data_fetcher import get_nifty_data
# from analysis.sentiment_analyzer import SentimentAnalyzer
# from models.predictor import CEPEPredictor
#
# # Get data
# data = get_nifty_data()
#
# # Analyze sentiment
# sentiment = SentimentAnalyzer(data)
# report = sentiment.generate_full_sentiment_report()
# print(f"Sentiment: {report['Sentiment']}")
#
# # Predict CE/PE
# predictor = CEPEPredictor(data)
# prediction = predictor.predict_ce_pe()
# print(f"Prediction: {prediction['Prediction']} ({prediction['Confidence']:.0%})")


# Example 3: Get Strike Recommendations
# ----------------------------------------
# from data.data_fetcher import DataFetcher
# from analysis.strike_selector import StrikeSelector
#
# fetcher = DataFetcher()
# data = fetcher.fetch_data()
# latest_close = fetcher.get_latest_data()['Close']
#
# selector = StrikeSelector(latest_close, data)
# strikes = selector.get_strike_recommendation(num_strikes=3)
# print("Best CE:", strikes['Bullish_Strikes']['Best_CE'])
# print("Best PE:", strikes['Bearish_Strikes']['Best_PE'])


# 6. OUTPUT
# =========
# The analyzer generates:
#
# 1. Console Output:
#    - Real-time market sentiment
#    - Strike recommendations
#    - Entry/Exit levels
#    - All technical indicators
#
# 2. JSON Report (auto-saved):
#    - Full sentiment analysis
#    - Strike selection details
#    - CE/PE prediction with reasoning
#    - Entry/Exit levels
#
# 3. Timestamps:
#    - All reports timestamped
#    - Easy to track daily analyses


# 7. CUSTOMIZATION
# =================
# Edit config.py to customize:
#    • Indicator periods (RSI, MACD, ATR, etc.)
#    • Sentiment weights (importance of each indicator)
#    • Strike spacing & selection criteria
#    • Prediction confidence thresholds
#    • Output directory locations


# 8. NEXT STEPS
# =============
# 1. Install dependencies:
#    pip install -r requirements.txt
#
# 2. Run the analyzer:
#    python main.py
#
# 3. Check the output folder for:
#    - JSON reports with full analysis
#    - All calculations and recommendations
#
# 4. For live trading:
#    - Integrate with broker APIs (Zerodha, etc.)
#    - Add position management
#    - Implement risk controls


print("=" * 70)
print("NIFTY 50 OPTIONS ANALYZER - QUICK START".center(70))
print("=" * 70)
print("\nSetup Instructions:")
print("1. cd to nifty_options_analyzer directory")
print("2. Run: pip install -r requirements.txt")
print("3. Run: python main.py")
print("\nFor more info, see comments in this file")
print("=" * 70)
