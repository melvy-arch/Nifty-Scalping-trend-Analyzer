# Configuration for Nifty 50 Options Analyzer - Intraday Scalping Edition

# Market Configuration
NIFTY_SPOT_SYMBOL = "^NSEI"  # Nifty 50 Index
NIFTY_FUTURES_SYMBOL = "NIFTYIT"

# Global Markets Configuration
GLOBAL_MARKETS = {
    "US_S&P500": "^GSPC",
    "US_NASDAQ": "^IXIC",
    "US_DOW": "^DJI",
    "EURO_STOXX50": "^STOXX50E",
    "UK_FTSE100": "^FTSE",
    "JAPAN_NIKKEI": "^N225",
    "CHINA_HANG_SENG": "^HSI",
    "CHINA_SHANGHAI": "000001.SS",
    "INDIA_SENSEX": "^BSESN",
    "VIX_VOLATILITY": "^VIX",
    "OIL_BRENT": "BZ=F",
    "GOLD": "GC=F",
    "USD_INR": "USDINR=X",
}

# TRADING MODE: 'INTRADAY' or 'SWING'
TRADING_MODE = "INTRADAY"

# Technical Indicators Configuration - Optimized for Intraday Scalping
INDICATORS_CONFIG = {
    # RSI Settings - Shorter periods for intraday
    "rsi_period": 7,  # Shorter for quick reversals (vs 14 for swing)
    "rsi_overbought": 70,
    "rsi_oversold": 30,
    
    # MACD Settings - Faster for intraday
    "macd_fast": 5,  # Vs 12 for swing
    "macd_slow": 13,  # Vs 26 for swing
    "macd_signal": 5,  # Vs 9 for swing
    
    # ATR Settings - Scalping uses tighter stops
    "atr_period": 9,  # Shorter for faster response
    "atr_multiplier": 1.0,  # Tighter stops (vs 2.0 for swing)
    
    # Volume settings
    "vwap_period": 9,  # Shorter for intraday
    
    # EMA Settings - Faster crossovers
    "ema_short": 5,  # Vs 9 for swing
    "ema_long": 13,  # Vs 21 for swing
    "ema_ultra_short": 3,  # For ultra-fast trades
    
    # Bollinger Bands - Tighter bands for scalping
    "bb_period": 14,
    "bb_std_dev": 1.5,  # Tighter bands (vs 2.0 for swing)
    
    "pivot_levels": 5,
}

# Strike Selection Configuration - Optimized for Scalping
STRIKE_CONFIG = {
    "strike_interval": 100,  # Nifty options have 100 point intervals
    "otm_range": 3,  # Fewer OTM strikes for scalping (vs 5 for swing)
    "atm_buffer": 100,  # Tighter range for scalping (vs 200)
    "preferred_delta": 0.70,  # Higher delta for quicker profit (vs 0.50)
}

# Expiry Selection Configuration
EXPIRY_CONFIG = {
    "default_expiry": "WEEKLY",  # WEEKLY or MONTHLY
    "expiry_logic": {
        "high_volatility": "WEEKLY",  # Shorter decay in high vol
        "medium_volatility": "WEEKLY",  # Default for scalping
        "low_volatility": "MONTHLY",  # Use monthly in calm markets
    },
    "time_to_expiry_hours": {
        "WEEKLY": {
            "optimal_min": 6,  # Min 6 hours to expiry
            "optimal_max": 36,  # Max 36 hours to expiry
            "max_trading_hours": 8,  # Stop trading 8 hours before expiry
        },
        "MONTHLY": {
            "optimal_min": 24,  # Min 1 day to expiry
            "optimal_max": 240,  # Max 10 days to expiry
            "max_trading_hours": 48,  # Stop trading 2 days before expiry
        },
    },
}

# Intraday Scalping Configuration
SCALPING_CONFIG = {
    "trading_intervals": ["5m", "15m"],  # 5-min and 15-min candles
    "data_lookback": "1h",  # Last 1 hour data
    "cache_duration": 300,  # Refresh every 5 minutes
    
    # Profit targets and stop losses
    "profit_targets": {
        "ultra_tight": 0.15,  # 0.15% points
        "tight": 0.25,  # 0.25% points
        "medium": 0.50,  # 0.50% points
        "wide": 1.0,  # 1.0% points
    },
    "stop_losses": {
        "ultra_tight": 0.10,  # 0.10% points
        "tight": 0.20,  # 0.20% points
        "medium": 0.35,  # 0.35% points
        "wide": 0.75,  # 0.75% points
    },
    
    # Risk/Reward ratios for scalping
    "min_rr_ratio": 1.5,  # Minimum 1:1.5 RR
    "target_rr_ratio": 2.0,  # Aim for 1:2.0 RR
    "max_trade_duration_minutes": 30,  # Exit after 30 min if no profit
    "max_daily_loss_percent": 1.0,  # Stop all trades if -1% daily loss
}

# Sentiment Analysis Configuration - Adjusted for Intraday
SENTIMENT_CONFIG = {
    "rsi_weight": 0.20,
    "macd_weight": 0.25,
    "vwap_weight": 0.15,
    "atr_weight": 0.15,
    "pivot_weight": 0.15,
    "global_market_weight": 0.05,  # Global markets impact
    "news_sentiment_weight": 0.05,  # News sentiment impact
}

# CE/PE Prediction Configuration - Scalping RTuned
PREDICTION_CONFIG = {
    "confidence_threshold": 0.65,  # Higher threshold for scalping
    "lookback_periods": [3, 6, 12],  # Shorter for intraday (5m, 10m, 20m)
    "min_signals": 3,  # Need more confirmations for quick trades
    "divergence_lookback": 10,  # Shorter lookback for divergences
}

# News & Sentiment Configuration
NEWS_CONFIG = {
    "sources": ["bloomberg", "cnbc", "reuters", "moneycontrol"],  # Financial news sources
    "keywords": ["nifty", "rupee", "rbi", "fii", "volatility", "market"],
    "sentiment_api": "newsapi",  # NewsAPI or similar
    "update_frequency": 300,  # Update every 5 minutes
    "impact_levels": {
        "high": 1.0,
        "medium": 0.5,
        "low": 0.2,
    },
}

# Global Market Correlation Configuration
GLOBAL_CORRELATION = {
    "correlation_threshold": 0.5,  # Strong correlation
    "update_frequency": 900,  # Update every 15 minutes
    "us_market_hours": "09:30-16:00 EST",  # When US markets are open
    "europe_market_hours": "08:00-16:30 GMT",  # European hours
    "asia_market_hours": "08:15-15:30 JST",  # Japan Nikkei hours
}

# Data fetch settings - Intraday Optimized
DATA_CONFIG = {
    "period": "1d",  # Still fetch 1 day for context, but use intraday intervals
    "intervals": {
        "INTRADAY": "5m",  # 5-minute candles for scalping
        "SWING": "1d",  # Daily candles for swing
    },
    "cache_dir": "./data/cache",
    "cache_duration": 300,  # 5-minute cache
}

# Output Configuration - Enhanced for Intraday
OUTPUT_CONFIG = {
    "report_dir": "./output",
    "plot_dir": "./output/plots",
    "csv_dir": "./output/csv",
    "trade_log_dir": "./output/trades",  # Log each trade
    "alerts_dir": "./output/alerts",  # Alert logs
}

# Logging Configuration
LOGGING_CONFIG = {
    "log_level": "INFO",
    "log_file": "./output/logs/analyzer.log",
    "trade_log_file": "./output/logs/trades.log",
}
