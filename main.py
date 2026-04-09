"""
Nifty 50 Options Analyzer - Intraday Scalping Edition
Integrates all components for intraday scalping analysis with global/news sentiment
"""

import sys
import warnings
from datetime import datetime
import json
import pandas as pd
import numpy as np

# Suppress FutureWarnings from pandas
warnings.filterwarnings('ignore', category=FutureWarning)

# Import all modules
from data.data_fetcher import DataFetcher
from indicators.technical_indicators import TechnicalIndicators
from analysis.sentiment_analyzer import SentimentAnalyzer
from analysis.strike_selector import StrikeSelector
from analysis.expiry_selector import ExpirySelector
from analysis.global_markets import GlobalMarketsAnalyzer
from analysis.news_sentiment import NewsSentimentAnalyzer
from analysis.support_resistance import SupportResistanceDetector
from analysis.breakout_detector import BreakoutDetector
from analysis.candlestick_patterns import CandlestickPatternAnalyzer
from analysis.open_interest import OpenInterestAnalyzer
from analysis.final_recommendation import FinalRecommendationGenerator
from analysis.realtime_monitor import RealTimeMonitor, SignalWaitMonitor
from analysis.opportunity_predictor import OpportunityPredictor
from analysis.social_media_analyzer import SocialMediaAnalyzer
from models.predictor import CEPEPredictor
from config import DATA_CONFIG, OUTPUT_CONFIG, TRADING_MODE, SCALPING_CONFIG


class NiftyAnalyzer:
    """Main analyzer class for intraday scalping strategy"""
    
    def __init__(self, force_refresh=False, trading_mode=None):
        print("=" * 70)
        print("NIFTY 50 OPTIONS ANALYZER - INTRADAY SCALPING".center(70))
        print("=" * 70)
        print()
        
        self.trading_mode = trading_mode or TRADING_MODE
        print(f"Trading Mode: {self.trading_mode.upper()}")
        print()
        
        # Fetch market data with appropriate interval
        self.fetcher = DataFetcher(trading_mode=self.trading_mode)
        self.data = self.fetcher.fetch_data(use_cache=True, force_refresh=force_refresh)
        
        if self.data is None:
            raise Exception("Failed to fetch market data")
        
        # Extract latest values
        self.latest = self.fetcher.get_latest_data()
        latest_close_val = self.latest["Close"]
        self.spot_price = latest_close_val.item() if hasattr(latest_close_val, 'item') else float(latest_close_val)
        
        # Initialize all analyzers
        self.indicators = TechnicalIndicators(self.data, trading_mode=self.trading_mode)
        self.sentiment = SentimentAnalyzer(self.data)
        self.strike_selector = StrikeSelector(self.spot_price, self.data)
        self.predictor = CEPEPredictor(self.data)
        
        # Initialize new modules for scalping
        self.expiry_selector = ExpirySelector()
        self.global_markets = GlobalMarketsAnalyzer()
        self.news_analyzer = NewsSentimentAnalyzer()
        
        # Initialize enhanced analysis modules
        self.sr_detector = SupportResistanceDetector(self.data)
        self.breakout_detector = BreakoutDetector(self.data)
        self.pattern_analyzer = CandlestickPatternAnalyzer(self.data)
        self.oi_analyzer = OpenInterestAnalyzer(self.spot_price)
        
        # Initialize real-time monitoring
        self.realtime_monitor = None
        
        # Opportunity predictor (will be initialized after indicators)
        self.opportunity_predictor = None
        
        # Social media analyzer (new - for influencer sentiment)
        self.social_media_analyzer = SocialMediaAnalyzer()
        
        # Results storage
        self.results = {}
    
    def run_analysis(self):
        """Run complete intraday scalping analysis"""
        print(f"\nDATE/TIME: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"SPOT: ₹{self.spot_price:.2f}")
        print(f"MODE: {self.trading_mode} SCALPING")
        print()
        
        # 0. Expiry Selection & Global Markets (new for scalping)
        print("-" * 70)
        print("0. EXPIRY DATE & GLOBAL MARKET ANALYSIS".ljust(70))
        print("-" * 70)
        self._analyze_expiry_and_global()
        
        # Information from news
        print("\n" + "-" * 70)
        print("1. NEWS & EVENT SENTIMENT".ljust(70))
        print("-" * 70)
        self._analyze_news_sentiment()
        
        # 2. Market Sentiment Analysis
        print("\n" + "-" * 70)
        print("2. MARKET SENTIMENT ANALYSIS".ljust(70))
        print("-" * 70)
        self._analyze_sentiment()
        
        # 3. Strike Selection
        print("\n" + "-" * 70)
        print("3. OPTION STRIKE SELECTION".ljust(70))
        print("-" * 70)
        self._select_strikes()
        
        # 4. CE/PE Prediction
        print("\n" + "-" * 70)
        print("4. CE/PE PREDICTION".ljust(70))
        print("-" * 70)
        self._predict_ce_pe()
        
        # 5. Technical Indicators Overview
        print("\n" + "-" * 70)
        print("5. KEY TECHNICAL INDICATORS".ljust(70))
        print("-" * 70)
        self._show_indicators()
        
        # 6. Trading Setup for Scalping
        print("\n" + "-" * 70)
        print("6. RECOMMENDED SCALPING SETUP".ljust(70))
        print("-" * 70)
        self._show_scalping_setup()
        
        # 7. Real-Time Entry Opportunity Predictor (NEW!)
        print("\n" + "-" * 70)
        print("7. REAL-TIME ENTRY OPPORTUNITY PREDICTOR".ljust(70))
        print("-" * 70)
        self._detect_opportunities()
        
        # 8. Social Media Influencer Sentiment Analysis (NEW!)
        print("\n" + "-" * 70)
        print("8. SOCIAL MEDIA INFLUENCER SENTIMENT ANALYSIS".ljust(70))
        print("-" * 70)
        self._analyze_social_media()
        
        # Save results
        self._save_report()
        
    def _analyze_expiry_and_global(self):
        """Analyze expiry dates and global market sentiment"""
        try:
            # Get global market sentiment
            print("Fetching global market data...")
            self.global_markets.fetch_global_market_data(period='1d', interval='1h')
            global_sentiment = self.global_markets.get_comprehensive_global_sentiment()
            self.results['global_sentiment'] = global_sentiment
            
            print(f"Global Sentiment: {global_sentiment['overall_sentiment']} (Score: {global_sentiment['global_strength_score']})")
            print(f"  US Markets: {global_sentiment['us_markets'].get('us_sentiment', 'NO_DATA')}")
            print(f"  EU Markets: {global_sentiment['eu_markets'].get('eu_sentiment', 'NO_DATA')}")
            print(f"  Asia Markets: {global_sentiment['asia_markets'].get('asia_sentiment', 'NO_DATA')}")
            print(f"  VIX Signal: {global_sentiment['fx_commodities']['vix_signal']}")
            
        except Exception as e:
            print(f"[WARNING] Could not fetch global market data: {e}")
        
        try:
            # Expiry selection
            print("\nExpiry Date Selection:")
            expiry_rec = self.expiry_selector.recommend_expiry(volatility_level='medium')
            self.results['expiry'] = expiry_rec
            
            expiry_type = expiry_rec['recommended_type']
            expiry_datetime = expiry_rec['expiry_datetime']
            time_hours = expiry_rec['time_hours_int']
            
            print(f"  Recommended: {expiry_type} Expiry")
            print(f"  Date/Time: {expiry_datetime.strftime('%Y-%m-%d %H:%M')}")
            print(f"  Time to Expiry: {time_hours}h {expiry_rec['time_minutes']}m")
            print(f"  Trading Status: {'ACTIVE' if not expiry_rec['should_stop_trading'] else 'STOP TRADING (too close to expiry)'}")
            
        except Exception as e:
            print(f"[WARNING] Could not perform expiry analysis: {e}")
    
    def _analyze_news_sentiment(self):
        """Analyze news and events impact"""
        try:
            news_rec = self.news_analyzer.get_trading_recommendation_from_news()
            self.results['news'] = news_rec
            
            print(f"Recommendation: {news_rec['recommendation']}")
            print(f"Reason: {news_rec['reason']}")
            print(f"Action: {news_rec['suggested_action']}")
            
            details = news_rec['details']
            if details.get('high_impact_event_today'):
                print("[CAUTION] High-impact event scheduled today!")
            if details.get('high_impact_event_tomorrow'):
                print("[CAUTION] High-impact event scheduled tomorrow!")
                
        except Exception as e:
            print(f"[WARNING] Could not analyze news sentiment: {e}")
    
    def _analyze_sentiment(self):
        """Run sentiment analysis"""
        report = self.sentiment.generate_full_sentiment_report()
        self.results['sentiment'] = report
        
        sentiment_score = report['Sentiment_Score']
        sentiment_text = report['Sentiment']
        recommendation = report['Recommendation']
        
        print(f"Overall Sentiment: {sentiment_text}")
        print(f"Sentiment Score: {sentiment_score}/100")
        print(f"Recommendation: {recommendation}")
        print()
        
        print(f"\nRSI ({report['RSI']['Value']:.1f}):")
        print(f"  ├─ Status: {report['RSI']['Signal']}")
        print(f"  └─ Strength: {report['RSI']['Strength']:.0%}")
        
        print(f"\nMACD ({report['MACD']['Value']:.2f}):")
        print(f"  ├─ Direction: {report['MACD']['Direction']}")
        print(f"  ├─ Signal Line: {report['MACD']['Signal_Line']:.2f}")
        print(f"  └─ Strength: {report['MACD']['Strength']:.0%}")
        
        print(f"\nVWAP ({report['VWAP']['VWAP']:.2f}):")
        print(f"  ├─ Close: {report['VWAP']['Close']:.2f}")
        print(f"  ├─ Position: {report['VWAP']['Position']} VWAP")
        print(f"  └─ Strength: {report['VWAP']['Strength']:.0%}")
        
        print(f"\nATR & Volatility:")
        print(f"  ├─ ATR: {report['ATR']['ATR']:.2f} ({report['ATR']['ATR_Percent']:.2f}%)")
        print(f"  └─ Status: {report['ATR']['Volatility']} Volatility")
        
        print(f"\nPivot Points:")
        print(f"  ├─ R2: {report['Pivot_Points']['R2']:.0f}")
        print(f"  ├─ R1: {report['Pivot_Points']['R1']:.0f}")
        print(f"  ├─ Pivot: {report['Pivot_Points']['Pivot']:.0f}")
        print(f"  ├─ S1: {report['Pivot_Points']['S1']:.0f}")
        print(f"  ├─ S2: {report['Pivot_Points']['S2']:.0f}")
        print(f"  └─ Zone: {report['Pivot_Points']['Zone']}")
    
    def _select_strikes(self):
        """Select best strikes"""
        recommendation = self.strike_selector.get_strike_recommendation(num_strikes=3)
        self.results['strike_selection'] = recommendation
        
        print(f"ATM Strike: ₹{recommendation['ATM_Strike']:.0f}")
        print(f"Current Spot: ₹{recommendation['Current_Spot']:.2f}")
        print()
        
        print("[BULLISH] Call Strikes:")
        print(f"  ├─ Best CE: ₹{recommendation['Bullish_Strikes']['Best_CE']:.0f}")
        print(f"  └─ Alternatives: ₹{', ₹'.join(map(str, recommendation['Bullish_Strikes']['Alternative_CEs']))}")
        
        print("\n[BEARISH] Put Strikes:")
        print(f"  ├─ Best PE: ₹{recommendation['Bearish_Strikes']['Best_PE']:.0f}")
        print(f"  └─ Alternatives: ₹{', ₹'.join(map(str, recommendation['Bearish_Strikes']['Alternative_PEs']))}")
        
        # Show special setups
        strangle = self.strike_selector.get_strangle_setup()
        straddle = self.strike_selector.get_straddle_setup()
        
        print(f"\n[STRANGLE] Long Volatility Play:")
        print(f"  ├─ Long CE: ₹{strangle['Long_CE']:.0f}")
        print(f"  └─ Long PE: ₹{strangle['Long_PE']:.0f}")
        
        print(f"\n[STRADDLE] High Volatility Play:")
        print(f"  └─ Strike: ₹{straddle['Strike']:.0f}")
    
    def _predict_ce_pe(self):
        """Predict CE or PE"""
        prediction = self.predictor.predict_ce_pe()
        self.results['prediction'] = prediction
        
        pred_type = prediction['Prediction']
        confidence = prediction['Confidence']
        ce_score = prediction['CE_Score']
        pe_score = prediction['PE_Score']
        ce_prob = prediction['CE_Win_Probability']
        pe_prob = prediction['PE_Win_Probability']
        signal_strength = prediction['Signal_Strength']
        
        emoji = "UP" if pred_type == 'CE' else "DOWN" if pred_type == 'PE' else "NEUTRAL"
        print(f"\nPREDICTION: {emoji} - {pred_type.upper()}")
        print(f"Confidence: {confidence:.0%}")
        print(f"CE Score: {ce_score:.2f}")
        print(f"PE Score: {pe_score:.2f}")
        print(f"Signal Strength: {signal_strength:.1f}%")
        
        # WIN PROBABILITIES
        print(f"\n[WIN PROBABILITIES]")
        print(f"  CE Win Probability: {ce_prob:.1f}%")
        print(f"  PE Win Probability: {pe_prob:.1f}%")
        print(f"  CE vs PE Ratio: 1:{prediction['Win_Probability_Ratio']:.2f}")
        
        # Favorable condition indicator
        if ce_prob >= 65 or pe_prob >= 65:
            favorable_type = "CE" if ce_prob > pe_prob else "PE"
            print(f"  ✓ {favorable_type} is FAVORABLE ({max(ce_prob, pe_prob):.1f}% win probability)")
        else:
            print(f"  • Both signals need confirmation (low probabilities)")
        
        print(f"\nSignal Breakdown:")
        for i, reason in enumerate(prediction['Reasoning'], 1):
            print(f"  {i}. {reason}")
        
        # Entry/Exit levels
        entry_exit = self.predictor.get_entry_exit_levels(self.spot_price)
        self.results['entry_exit'] = entry_exit
        
        print(f"\n[ENTRY/EXIT] Levels:")
        print(f"  ├─ Entry: ₹{entry_exit['Entry']:.2f}")
        print(f"  ├─ Target: ₹{entry_exit['Target']:.2f}")
        print(f"  ├─ Stop Loss: ₹{entry_exit['Stop_Loss']:.2f}")
        print(f"  └─ RR Ratio: 1:{entry_exit['Risk_Reward']:.2f}")
    
    def _show_indicators(self):
        """Display key technical indicators"""
        latest = self.indicators.get_latest_indicators()
        
        # Helper function to extract scalar value
        def get_scalar(val):
            if hasattr(val, 'item'):
                return val.item()
            elif isinstance(val, pd.Series) and len(val) > 0:
                return val.iloc[-1]
            return float(val)
        
        # Helper function to safely format numbers
        def safe_format(val, fmt=".2f"):
            val = get_scalar(val)
            if pd.isna(val) or (isinstance(val, float) and np.isnan(val)):
                return "N/A"
            return f"{val:{fmt}}"
        
        print(f"Close: ₹{safe_format(latest['Close'], '.2f')}")
        print(f"RSI(14): {safe_format(latest['RSI'], '.1f')}")
        print(f"MACD: {safe_format(latest['MACD'], '.4f')}")
        print(f"MACD Signal: {safe_format(latest['MACD_Signal'], '.4f')}")
        print(f"MACD Histogram: {safe_format(latest['MACD_Histogram'], '.4f')}")
        print(f"ATR(14): {safe_format(latest['ATR'], '.2f')}")
        print(f"VWAP: ₹{safe_format(latest['VWAP'], '.2f')}")
        print(f"EMA(9): ₹{safe_format(latest['EMA_9'], '.2f')}")
        print(f"EMA(21): ₹{safe_format(latest['EMA_21'], '.2f')}")
        print(f"SMA(20): ₹{safe_format(latest['SMA_20'], '.2f')}")
        print(f"Trailing Stop: ₹{safe_format(latest['Trailing_Stop'], '.2f')}")
        print(f"BB Upper: ₹{safe_format(latest['BB_Upper'], '.2f')}")
        print(f"BB Middle: ₹{safe_format(latest['BB_Middle'], '.2f')}")
        print(f"BB Lower: ₹{safe_format(latest['BB_Lower'], '.2f')}")
    
    def _show_scalping_setup(self):
        """Show recommended SCALPING setup with tight targets and stops"""
        prediction = self.results['prediction']
        strikes = self.results['strike_selection']
        entry_exit = self.results['entry_exit']
        expiry_info = self.results.get('expiry', {})
        
        pred_type = prediction['Prediction']
        ce_prob = prediction['CE_Win_Probability']
        pe_prob = prediction['PE_Win_Probability']
        expiry_type = expiry_info.get('recommended_type', 'WEEKLY')
        
        # Get scalping-optimized targets and stops based on expiry
        scalp_setup = self.expiry_selector.get_dynamic_targets_and_stops(
            entry_price=entry_exit.get('Entry', self.spot_price),
            expiry_type=expiry_type
        )
        
        if pred_type == 'CE':
            strike_price = strikes['Bullish_Strikes']['Best_CE']
            strategy = "LONG CALL (BUY CE)"
        elif pred_type == 'PE':
            strike_price = strikes['Bearish_Strikes']['Best_PE']
            strategy = "LONG PUT (BUY PE)"
        else:
            print(f"\n➤ SIGNAL STATUS: WAITING FOR CONFIRMATION")
            print(f"No clear direction yet. Monitor will notify when conditions become favorable.")
            print(f"\nCurrent Probabilities:")
            print(f"  CE: {ce_prob:.1f}% | PE: {pe_prob:.1f}%")
            
            # Offer to start real-time monitoring
            print(f"\nOptions:")
            print(f"  1. Start real-time monitor to notify when signal becomes favorable")
            print(f"  2. Continue with manual checks")
            
            return
        
        print(f"\nSignal Type: {self.results['sentiment']['Recommendation']}")
        print(f"Strategy: {strategy}")
        print(f"Strike Price: ₹{strike_price:.0f}")
        print(f"Expiry: [{expiry_type}] {expiry_info.get('expiry_datetime', 'N/A')}")
        
        print(f"\n[SCALPING ENTRY/EXIT] - Optimized for {self.trading_mode}")
        print(f"  Entry Price: ₹{scalp_setup['entry_price']:.2f}")
        print(f"  Profit Target: ₹{scalp_setup['profit_target']:.2f} (+{scalp_setup['profit_target_percent']:.2f}%)")
        print(f"  Stop Loss: ₹{scalp_setup['stop_loss']:.2f} (-{scalp_setup['stop_loss_percent']:.2f}%)")
        print(f"  Risk/Reward: 1:{scalp_setup['risk_reward_ratio']:.2f}")
        
        print(f"\n[TRADE CONSTRAINTS]")
        print(f"  Max Duration: {SCALPING_CONFIG['max_trade_duration_minutes']} minutes")
        print(f"  Min RR Ratio: 1:{SCALPING_CONFIG['min_rr_ratio']:.1f}")
        print(f"  Daily Loss Limit: -{SCALPING_CONFIG['max_daily_loss_percent']:.1f}%")
        
        # Theta decay warning
        if expiry_type == 'WEEKLY' and expiry_info.get('time_hours_int', 0) < 4:
            print(f"\n[WARNING] Less than 4 hours to expiry - rapid theta decay!")
            print(f"Consider using {SCALPING_CONFIG['profit_targets']['ultra_tight']}% targets only")
    
    def wait_for_favorable_signal(self, max_minutes=30, check_interval=30):
        """
        When signal is NEUTRAL, wait and monitor for favorable conditions
        
        Args:
            max_minutes: Maximum time to wait before giving up
            check_interval: Check every N seconds
        """
        prediction = self.results['prediction']
        
        if prediction['Prediction'] != 'NEUTRAL':
            print(f"\n[INFO] Signal is not NEUTRAL (~{prediction['Prediction']}), no need to wait")
            return None
        
        print(f"\n" + "=" * 70)
        print(f"WAITING FOR FAVORABLE SIGNAL - Real-Time Monitor Active".center(70))
        print(f"=" * 70)
        
        # Create signal wait monitor
        monitor = SignalWaitMonitor(prediction)
        
        # Wait for favorable signal
        favorable_signal = monitor.wait_for_favorable_signal(
            max_wait_minutes=max_minutes,
            check_interval=check_interval
        )
        
        if favorable_signal:
            # Update results
            self.results['favorable_signal_found'] = favorable_signal
            print(f"\n[SUCCESS] Favorable signal detected!")
            self._display_favorable_signal(favorable_signal)
            return favorable_signal
        else:
            print(f"\n[INCOMPLETE] Monitoring ended without favorable signal")
            return None
    
    def _display_favorable_signal(self, favorable_signal):
        """Display favorable signal details"""
        signal_type = favorable_signal['signal_type']
        prob = favorable_signal['probability']
        strength = favorable_signal['signal_strength']
        
        print(f"\n" + "-" * 70)
        print(f"[FAVORABLE SIGNAL DETAILS]".ljust(70))
        print(f"-" * 70)
        
        print(f"Signal Type: {signal_type}")
        print(f"Win Probability: {prob:.1f}%")
        print(f"Signal Strength: {strength:.1f}%")
        print(f"Spot Price: ₹{favorable_signal['spot_price']:.2f}")
        
        print(f"\n[TRADE SETUP]")
        print(f"  Entry: ₹{favorable_signal['entry']:.2f}")
        print(f"  Target: ₹{favorable_signal['target']:.2f}")
        print(f"  Stop Loss: ₹{favorable_signal['stop_loss']:.2f}")
        print(f"  Risk/Reward: 1:{favorable_signal['risk_reward']:.2f}")
        
        print(f"\n[KEY SIGNALS]")
        for i, signal_reason in enumerate(favorable_signal['signals'][:3], 1):
            print(f"  {i}. {signal_reason}")
    
    def _show_trading_setup(self):
        """Show recommended trading setup"""
        prediction = self.results['prediction']
        strikes = self.results['strike_selection']
        entry_exit = self.results['entry_exit']
        
        pred_type = prediction['Prediction']
        
        if pred_type == 'CE':
            print(f"\n{self.results['sentiment']['Recommendation']} Signal Detected")
            print(f"Strategy: LONG CALL (CE)")
            print(f"Strike: ₹{strikes['Bullish_Strikes']['Best_CE']:.0f}")
            print(f"Entry: ₹{entry_exit['Entry']:.2f}")
            print(f"Target: ₹{entry_exit['Target']:.2f}")
            print(f"Stop Loss: ₹{entry_exit['Stop_Loss']:.2f}")
            
        elif pred_type == 'PE':
            print(f"\n{self.results['sentiment']['Recommendation']} Signal Detected")
            print(f"Strategy: LONG PUT (PE)")
            print(f"Strike: ₹{strikes['Bearish_Strikes']['Best_PE']:.0f}")
            print(f"Entry: ₹{entry_exit['Entry']:.2f}")
            print(f"Target: ₹{entry_exit['Target']:.2f}")
            print(f"Stop Loss: ₹{entry_exit['Stop_Loss']:.2f}")
        
        else:
            print(f"\nNo Clear Signal - HOLD")
            print(f"Wait for confirmation before taking positions")
    
    def _save_report(self):
        """Save analysis report to JSON"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"nifty_analysis_{timestamp}.json"
        
        import os
        os.makedirs(OUTPUT_CONFIG['report_dir'], exist_ok=True)
        
        filepath = os.path.join(OUTPUT_CONFIG['report_dir'], filename)
        
        with open(filepath, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        
        print(f"\n[OK] Report saved to: {filepath}")
    
    def start_realtime_monitor(self, check_interval=60):
        """
        Start real-time monitoring for signal improvements
        
        Args:
            check_interval: Check every N seconds
        """
        if self.realtime_monitor is None:
            self.realtime_monitor = RealTimeMonitor(symbol="^NSEI", check_interval=check_interval)
        
        self.realtime_monitor.start_monitoring()
        return self.realtime_monitor
    
    def stop_realtime_monitor(self):
        """Stop real-time monitoring"""
        if self.realtime_monitor:
            self.realtime_monitor.stop_monitoring()
    
    def get_realtime_alerts(self):
        """Get all favorable alerts from real-time monitor"""
        if self.realtime_monitor:
            return self.realtime_monitor.get_favorable_alerts()
        return []
    
    def get_realtime_summary(self):
        """Get current real-time signal summary"""
        if self.realtime_monitor:
            return self.realtime_monitor.get_signal_summary()
        return None
    
    def check_market_once(self):
        """Run a single market check"""
        if self.realtime_monitor is None:
            self.realtime_monitor = RealTimeMonitor(symbol="^NSEI", check_interval=60)
        
        return self.realtime_monitor.check_once()
    
    def _detect_opportunities(self):
        """Detect real-time entry and profit-booking opportunities"""
        try:
            # Initialize opportunity predictor
            self.opportunity_predictor = OpportunityPredictor(
                data=self.data,
                spot_price=self.spot_price,
                indicators=self.indicators,
                sentiment=self.sentiment,
                predictor=self.predictor
            )
            
            # Detect opportunities
            opps = self.opportunity_predictor.detect_opportunities()
            self.results['opportunities'] = opps
            
            # Display results
            print(f"\nAnalysis Timestamp: {opps['timestamp']}")
            print(f"Current Spot: ₹{opps['spot_price']:.2f}")
            
            # Volume Analysis
            print(f"\n[VOLUME ANALYSIS]")
            vol = opps['volume_signals']
            print(f"  Current: {vol.get('current_volume', 0):,.0f}")
            print(f"  20-bar Avg: {vol.get('avg_volume', 0):,.0f}")
            print(f"  Status: {vol.get('volume_quality', 'NORMAL')}")
            if vol.get('details'):
                print(f"  Details: {vol['details']}")
            
            # News Impact
            print(f"\n[NEWS & EVENTS IMPACT]")
            news = opps['news_signals']
            print(f"  Impact Level: {news.get('impact_level', 'LOW')}")
            print(f"  Affecting NIFTY: {'YES' if news.get('affecting_nifty') else 'NO'}")
            print(f"  Recommendation: {news.get('recommendation', 'HOLD')}")
            print(f"  Details: {news.get('details', 'No significant events')}")
            
            # Technical Signals
            print(f"\n[TECHNICAL SIGNALS]")
            tech = opps['technical_signals']
            print(f"  Overall Strength: {tech.get('overall_strength', 0):.1f}%")
            
            if tech.get('rsi_signal'):
                rsi_sig = tech['rsi_signal']
                print(f"  RSI: {rsi_sig['signal']} - {rsi_sig['reason']}")
            
            if tech.get('macd_signal'):
                macd_sig = tech['macd_signal']
                print(f"  MACD: {macd_sig['signal']} - {macd_sig['reason']}")
            
            if tech.get('vwap_signal'):
                vwap_sig = tech['vwap_signal']
                print(f"  VWAP: {vwap_sig['signal']} - {vwap_sig['reason']}")
            
            if tech.get('ma_crossover'):
                ma_sig = tech['ma_crossover']
                print(f"  EMA Crossover: {ma_sig['signal']} - {ma_sig['reason']}")
            
            # Open Interest
            print(f"\n[OPEN INTEREST ANALYSIS]")
            oi = opps['oi_signals']
            print(f"  OI Ratio (Call/Put): {oi.get('oi_ratio', 0):.2f}")
            print(f"  Signal: {oi.get('signal', 'NEUTRAL')}")
            print(f"  Interpretation: {oi.get('interpretation', 'Balanced')}")
            
            # Opportunities Summary
            summary = opps['summary']
            print(f"\n[OPPORTUNITIES SUMMARY]")
            print(f"  Total Opportunities Found: {summary.get('total_opportunities', 0)}")
            print(f"  High Confidence (>85%): {summary.get('high_confidence', 0)}")
            print(f"  Recommended Action: {summary.get('action', 'WAIT')}")
            
            # Display Best Opportunity
            if summary.get('best_opportunity'):
                best = summary['best_opportunity']
                print(f"\n[🎯 BEST OPPORTUNITY DETECTED]")
                print(f"  Type: {best.get('type', 'UNKNOWN')}")
                print(f"  Description: {best.get('description', 'N/A')}")
                print(f"  Score: {best.get('score', 0):.1f}/100")
                print(f"  Signal: {best.get('signal', 'N/A')}")
                print(f"  Confidence: {best.get('confidence', 0):.1f}%")
                
                if best.get('score', 0) >= 80:
                    print(f"\n  ⚡ HIGH-CONFIDENCE OPPORTUNITY ⚡")
                    print(f"  Recommended: {'📈 BUY CE' if best['signal'] == 'CE' else '📉 BUY PE'}")
                elif best.get('score', 0) >= 70:
                    print(f"\n  ✓ Good opportunity - Prepare to enter")
            
            # Detailed Opportunities
            if opps['opportunities']:
                print(f"\n[DETAILED OPPORTUNITIES]")
                for i, opp in enumerate(opps['opportunities'][:3], 1):  # Top 3
                    print(f"\n  #{i}. {opp.get('type', 'UNKNOWN')}")
                    print(f"     Description: {opp.get('description', 'N/A')}")
                    print(f"     Score: {opp.get('score', 0):.1f}/100")
                    print(f"     Signal: {opp.get('signal', 'N/A')}")
                    print(f"     Confidence: {opp.get('confidence', 0):.1f}%")
                    print(f"     Entry Type: {opp.get('entry_type', 'UNKNOWN')}")
                    print(f"     Profit Level: {opp.get('profit_level', 'NORMAL')}")
                    print(f"     Details: {opp.get('details', 'N/A')}")
            else:
                print(f"\n  ⏳ No strong opportunities detected at this time")
                print(f"  Action: Monitor for next signal")
            
        except Exception as e:
            print(f"[ERROR] Opportunity detection failed: {e}")
            import traceback
            traceback.print_exc()
    
    def _analyze_social_media(self):
        """Analyze social media influencer tweets for market sentiment"""
        try:
            # Fetch tweets from influencers
            self.social_media_analyzer.fetch_influencer_tweets(hours=6, use_samples=True)
            
            # Analyze tweets
            self.social_media_analyzer.analyze_tweets()
            
            # Get market prediction
            prediction = self.social_media_analyzer.get_market_prediction()
            
            # Store results
            self.results['social_media'] = self.social_media_analyzer.generate_report()
            
            # Display summary
            self.social_media_analyzer.display_summary()
            
            # Detailed sentiment breakdown
            analysis = self.social_media_analyzer.analysis_results
            if analysis:
                print("[INFLUENCER SENTIMENT BREAKDOWN]")
                for idx, tweet_analysis in enumerate(analysis.get('analysis', [])[:5], 1):
                    print(f"\n  {idx}. @{tweet_analysis['user']} ({tweet_analysis['name']})")
                    print(f"     Tweet: {tweet_analysis['text']}")
                    print(f"     Sentiment: {tweet_analysis['sentiment']['sentiment_type']} ({tweet_analysis['sentiment']['sentiment_score']:.1f}%)")
                    print(f"     Impact: {tweet_analysis['impact']['impact_type']}")
                    if tweet_analysis['sentiment']['sentiment_score'] > 70:
                        print(f"     ⭐ High conviction sentiment detected")
            
            # Market prediction summary
            if prediction:
                print("\n[INFLUENCER-BASED MARKET PREDICTION]")
                print(f"  Signal: {prediction['recommended_signal']} (from social sentiment)")
                print(f"  Confidence: {prediction['confidence_percentage']}%")
                print(f"  Action: {prediction['action_recommendation']}")
                
        except Exception as e:
            print(f"[ERROR] Social media analysis failed: {e}")
            import traceback
            traceback.print_exc()
    
    def save_report(self, filename=None):
        """Save analysis report to JSON - Legacy method"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"nifty_analysis_{timestamp}.json"
        
        import os
        os.makedirs(OUTPUT_CONFIG['report_dir'], exist_ok=True)
        
        filepath = os.path.join(OUTPUT_CONFIG['report_dir'], filename)
        
        with open(filepath, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        
        print(f"\n[OK] Report saved to: {filepath}")
        return filepath


def main():
    """Main entry point"""
    try:
        # Create analyzer - Force refresh to get latest data including current time
        analyzer = NiftyAnalyzer(force_refresh=True)
        
        # Run analysis
        analyzer.run_analysis()
        
        # Save report
        analyzer.save_report()
        
        print("\n" + "=" * 70)
        print("ANALYSIS COMPLETED SUCCESSFULLY".center(70))
        print("=" * 70)
        
        return 0
        
    except Exception as e:
        print(f"\n[ERROR] Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

