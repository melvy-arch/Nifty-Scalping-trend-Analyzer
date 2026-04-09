"""
=============================================================================
REAL-TIME ENTRY OPPORTUNITY PREDICTOR - USER GUIDE
=============================================================================

NEW FEATURE: Step 7 - Real-Time Entry Opportunity Predictor
Now automatically detects profit-booking opportunities at the end of analysis!

=============================================================================
WHAT IT DOES
=============================================================================

The Opportunity Predictor continuously analyzes LIVE market data to identify:

1. VOLUME ANOMALIES
   ✓ Sudden volume spikes (50%+ above average)
   ✓ Volume dips (30%+ below average)
   ✓ Trend-confirming or reversal-suggesting volume patterns

2. NEWS-DRIVEN OPPORTUNITIES
   ✓ High-impact economic events today/tomorrow
   ✓ Which news affects NIFTY 50 directly
   ✓ Recommendation based on event type
   ✓ Automatic position sizing adjustment

3. TECHNICAL SIGNAL CONFIRMATIONS
   ✓ RSI overbought/oversold conditions
   ✓ MACD crossovers and direction
   ✓ VWAP price action confirmation
   ✓ EMA trend alignment
   ✓ Combined signal strength (0-100%)

4. OPEN INTEREST STRUCTURE
   ✓ Call/Put OI ratio analysis
   ✓ Bullish (high call OI) vs Bearish (high put OI) structures
   ✓ Opportunity detection based on OI levels

5. PROFIT-BOOKING OPPORTUNITIES
   ✓ Volume Spike with Technical Confirmation
   ✓ Accumulation Zones (Volume Dips)
   ✓ News-Driven Moves
   ✓ High OI Support Setups

=============================================================================
HOW TO USE IT (AUTOMATIC)
=============================================================================

The opportunity predictor runs AUTOMATICALLY at the end of every analysis:

```powershell
cd "c:\Users\melvi\OneDrive\Desktop\stat project\Nifty analyser\nifty_options_analyzer"
python main.py
```

Output will include:

--------------------------------------
7. REAL-TIME ENTRY OPPORTUNITY PREDICTOR
--------------------------------------

[VOLUME ANALYSIS]
  Current: 1,234,567
  20-bar Avg: 1,000,000
  Status: SPIKE
  Details: Volume spike: 23.5% above average

[NEWS & EVENTS IMPACT]
  Impact Level: HIGH
  Affecting NIFTY: YES
  Recommendation: CAUTIOUS
  Details: High-impact event TODAY

[TECHNICAL SIGNALS]
  Overall Strength: 71.2%
  RSI: BUY - Oversold (RSI: 25.3)
  MACD: BUY - MACD above signal line
  VWAP: BUY - Price above VWAP
  EMA Crossover: BUY - EMA9 > EMA21

[OPEN INTEREST ANALYSIS]
  OI Ratio (Call/Put): 1.85
  Signal: BULLISH
  Interpretation: High Call OI - Upside threat

[OPPORTUNITIES SUMMARY]
  Total Opportunities Found: 3
  High Confidence (>85%): 2
  Recommended Action: BUY

[🎯 BEST OPPORTUNITY DETECTED]
  Type: VOLUME_SPIKE
  Description: Volume Spike Detected - Trend Continuation
  Score: 87.5/100
  Signal: CE
  Confidence: 87.5%
  
  ⚡ HIGH-CONFIDENCE OPPORTUNITY ⚡
  Recommended: 📈 BUY CE

[DETAILED OPPORTUNITIES]
  #1. VOLUME_SPIKE
     Description: Volume Spike Detected - Trend Continuation
     Score: 87.5/100
     Signal: CE
     Confidence: 87.5%
     Entry Type: AGGRESSIVE
     Profit Level: NORMAL
     Details: Sudden volume increase (23.5%) with 71.2% technical strength

  #2. NEWS_DRIVEN
     Description: News Impact on NIFTY 50
     Score: 78.3/100
     Signal: CE
     Confidence: 78.3%
     Entry Type: REACTIVE
     Profit Level: HIGH
     Details: High-impact event - HIGH impact

  #3. HIGH_OI_CALL
     Description: High Call Open Interest - Bullish Signal
     Score: 72.1/100
     Signal: CE
     Confidence: 72.1%
     Entry Type: TECHNICAL
     Profit Level: NORMAL
     Details: Call OI 1.85x Put OI - Strong bullish structure

=============================================================================
OPPORTUNITY SCORING EXPLAINED
=============================================================================

Each opportunity gets a composite SCORE (0-100):

Score Calculation:
  25% - Volume Factor          (spike/dip intensity)
  30% - Technical Strength     (RSI/MACD/VWAP/EMA alignment)
  15% - News Impact           (event importance)
  20% - OI Support           (call/put ratio)
  10% - CE/PE Probability     (from prediction model)

SCORE INTERPRETATION:

  80-100: ⚡ EXCELLENT - High confidence, Ready to trade
  70-79:   ✓ GOOD - Favorable setup, Monitor closely
  60-69:   ⚠ MODERATE - Mixed signals, Use tight stops
  50-59:   ⏳ WEAK - Better opportunities expected
  < 50:    ⛔ POOR - Skip this opportunity

=============================================================================
OPPORTUNITY TYPES
=============================================================================

1. VOLUME SPIKE
   What: Sudden 50%+ volume increase with price movement
   Trigger: Volume spike + Technical confirmation
   Best For: Trend continuation trades
   Entry: AGGRESSIVE (market order)
   Profit Level: NORMAL to HIGH
   Example: Price rises on 2x volume after news event

2. ACCUMULATION
   What: Low volume with bullish indicators
   Trigger: 30%+ volume dip + Strong technical signals
   Best For: Swing trades into key levels
   Entry: Conservative (limit order)
   Profit Level: HIGH
   Example: Quiet accumulation before breakout

3. NEWS DRIVEN
   What: Economic event directly affecting NIFTY
   Trigger: High-impact event + Matching technical signals
   Best For: News-trading strategies
   Entry: REACTIVE (after news release)
   Profit Level: HIGH (quick moves expected)
   Example: RBI decision, GDP release causing move

4. HIGH_OI_CALL
   What: Bullish open interest structure
   Trigger: Call OI > 1.5x Put OI + Technical confirmation
   Best For: Technical breakout confirmation
   Entry: TECHNICAL (at support/resistance levels)
   Profit Level: NORMAL
   Example: Calls piling up before resistance

5. HIGH_OI_PUT
   What: Bearish open interest structure
   Trigger: Put OI > 1.5x Call OI + Technical confirmation
   Best For: Technical breakdown confirmation
   Entry: TECHNICAL (at resistance/support levels)
   Profit Level: NORMAL
   Example: Puts piling up below support

=============================================================================
HOW TO READ VOLUME ANALYSIS
=============================================================================

Normal Volume Day:
  Status: NORMAL
  Meaning: Expected trading volume, no special signals
  Action: Fall back to technical analysis

Volume Spike (50%+ above average):
  Status: SPIKE
  Spike Strength: 45.5%
  Meaning: Sudden buying/selling interest
  Action: Look for trend continuation or reversal

Volume Dip (30%+ below average):
  Status: DIP
  Dip Strength: 25.3%
  Meaning: Market is quiet/consolidating
  Action: Watch for accumulation before breakout

=============================================================================
HOW TO READ TECHNICAL SIGNALS
=============================================================================

Overall Strength: Shows combined indicator alignment (0-100%)
- 80%+: Very strong, high confidence
- 60-79%: Good alignment of signals
- 50-59%: Mixed signals, use caution
- <50%: Weak setup, avoid

Each Signal Shows:
  Signal Direction: BUY or SELL
  Reason: Why the signal is generated
  Strength: Confidence in that specific signal

Example:
  RSI: BUY - Oversold (RSI: 25.3)
  └─ RSI dipped below 30 (oversold) so signal is BUY
  
  MACD: BUY - MACD above signal line
  └─ MACD crossed above signal line (bullish crossover)
  
  VWAP: BUY - Price above VWAP
  └─ Close price is trading above volume-weighted avg price

=============================================================================
HOW TO READ OPEN INTEREST
=============================================================================

OI Ratio = Call OI / Put OI

Interpretation:
  > 1.5: BULLISH - More calls piling up (upside threat)
  0.67 to 1.5: BALANCED - Fairly even structure
  < 0.67: BEARISH - More puts piling up (downside threat)

Example 1:
  OI Ratio: 2.50
  Signal: BULLISH
  Meaning: 2.5x more calls than puts - traders betting on upside
  
Example 2:
  OI Ratio: 0.40
  Signal: BEARISH
  Meaning: 2.5x more puts than calls - traders betting on downside

=============================================================================
BEST PRACTICES
=============================================================================

✓ DO:
- Check the Best Opportunity FIRST
- Look at Confidence % as measure of reliability
- Combine multiple signals (volume + news + technical + OI)
- Use Entry Type to decide your order strategy
- Follow Profit Level guidance for position sizing
- Monitor for 5-10 minutes after entry
- Use recommended stop losses

✗ DON'T:
- Trade on volume anomalies alone (always confirm with technicals)
- Ignore news impact when it's HIGH
- Trade when technical strength is < 50%
- Enter immediately at signal; wait for confirmation
- Trade opportunity scores < 70 unless you're aggressive
- Ignore open interest structure reversals

⚠ CAUTION:
- High opportunity scores can reverse if news changes
- Volume spikes don't always lead to continues (can be fakes)
- News impact can continue beyond official release time
- OI changes based on expiry changes and rollover

=============================================================================
REAL-WORLD EXAMPLES
=============================================================================

EXAMPLE 1: Strong Volume Spike Opportunity

Output Shows:
  [VOLUME ANALYSIS]
    Status: SPIKE (45.5% above average)
  [TECHNICAL SIGNALS]
    Overall Strength: 78.3%
    RSI: BUY - Oversold
    MACD: BUY - Above signal
    VWAP: BUY - Price above VWAP
  [NEWS & EVENTS IMPACT]
    Impact Level: LOW
  [OPPORTUNITIES SUMMARY]
    Total: 1, High Confidence: 1
    Best Opportunity: VOLUME_SPIKE, Score: 85.2/100

INTERPRETATION:
✓ Volume increase confirms the move
✓ Multiple technicals aligned (78.3%)
✓ No news confusion
✓ Score 85.2 = High confidence

ACTION:
✓ BUY CE Signal confirmed
✓ Use AGGRESSIVE entry (market order)
✓ Entry range: Current price ± 0.25%
✓ Target: +0.5% to 1.5%
✓ Stop Loss: Volume support level

---

EXAMPLE 2: News-Driven But Mixed Technicals

Output Shows:
  [NEWS & EVENTS IMPACT]
    Impact Level: HIGH
    Affecting NIFTY: YES (RBI Decision today)
  [TECHNICAL SIGNALS]
    Overall Strength: 52.3% (weak)
    RSI: SELL - Bullish RSI
    MACD: BUY - Above signal
  [VOLUME ANALYSIS]
    Status: NORMAL
  [OPPORTUNITIES SUMMARY]
    Total: 1, High Confidence: 0
    Best Opportunity: NEWS_DRIVEN, Score: 61.5/100

INTERPRETATION:
⚠ News is important but technicals unclear
⚠ Score 61.5 = Moderate confidence
⚠ Mixed signals (RSI says SELL, MACD says BUY)

ACTION:
⚠ WAIT for news release first
⚠ Don't trade blind into event
⚠ If you trade: use CONSERVATIVE entry
⚠ Tighter stops required (0.25% instead of 0.5%)

---

EXAMPLE 3: All Green - Perfect Setup

Output Shows:
  [VOLUME ANALYSIS]
    Status: SPIKE (55% above avg)
  [TECHNICAL SIGNALS]
    Overall Strength: 91.2%
  [NEWS & EVENTS IMPACT]
    Affecting NIFTY: YES (positive news)
  [OPEN INTEREST ANALYSIS]
    OI Ratio: 1.85 (BULLISH)
    Signal: BULLISH - High Call OI
  [OPPORTUNITIES SUMMARY]
    Best Opportunity: VOLUME_SPIKE, Score: 93.7/100

INTERPRETATION:
✓ Everything aligned perfectly
✓ Volume supports move
✓ Technicals very strong (91.2%)
✓ News is positive
✓ OI structure bullish
✓ Score 93.7 = Elite setup

ACTION:
✓ STRONG BUY Signal
✓ Use AGGRESSIVE entry immediately
✓ Can use normal position size
✓ Target: 1.0% - 2.0%
✓ Stop Loss: Slightly wider (0.75%)

=============================================================================
QUICK REFERENCE TABLE
=============================================================================

Score    | Confidence | Recommended Action | Entry Type
---------|------------|-------------------|------------
90-100   | Elite      | AGGRESSIVE BUY    | Market Order
80-89    | Excellent  | Confident BUY     | Market Order
70-79    | Good       | Prepare to Enter  | Limit Order
60-69    | Moderate   | MONITOR & WAIT    | Limit Order
50-59    | Weak       | SKIP or SMALL POS | Avoid
<50      | Poor       | SKIP completely   | Avoid

Volume   | Status      | Meaning
---------|-------------|------------------------
>1.5x    | SPIKE       | Strong directional move
0.7-1.5x | NORMAL      | Expected trading volume
<0.7x    | DIP         | Quiet/Accumulation zone

Signal Strength | Interpretation | Action
----------------|----------------|-------
>80%            | Very Strong    | Proceed confidently
60-79%          | Good           | Can proceed with caution
50-59%          | Mixed          | Use tight stops
<50%            | Weak           | Skip opportunity

=============================================================================
SUMMARY
=============================================================================

The Real-Time Entry Opportunity Predictor provides:

1. ✓ Automatic opportunity detection
2. ✓ Comprehensive multi-factor analysis
3. ✓ Confidence scoring (0-100%)
4. ✓ Clear entry/exit guidance
5. ✓ Risk management recommendations
6. ✓ Live news & volume monitoring
7. ✓ Technical + OI confirmation
8. ✓ Profit-booking opportunity alerts

BEST USE:
- Run analysis at market open
- Check for opportunities with score > 75
- Enter on confirmed signals (wait for 1-2 minute candle close)
- Monitor position in real-time
- Exit on profit target or stop loss

Result: Higher probability entries with better risk/reward!

=============================================================================
"""
