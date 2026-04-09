#!/usr/bin/env python3
"""
Social Media Influencer Sentiment Analysis - Usage Examples
Track market influencers and predict Nifty 50 movements based on their tweets

Example Index:
1. Basic influencer sentiment analysis
2. Get market prediction from tweets
3. Detailed tweet analysis
4. Real-time influencer monitoring
5. API integration example (with Twitter credentials)
6. Filter tweets by influencer tier
7. Combined with technical analysis
8. Generate trading recommendations from social sentiment
"""

import sys
from datetime import datetime
from analysis.social_media_analyzer import SocialMediaAnalyzer


def example_1_basic_sentiment():
    """Example 1: Basic tweet collection and sentiment analysis"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Influencer Sentiment Analysis")
    print("="*70)
    
    analyzer = SocialMediaAnalyzer()
    
    # Fetch tweets from market influencers
    tweets = analyzer.fetch_influencer_tweets(hours=6, use_samples=True)
    print(f"\nFetched {len(tweets)} tweets from market influencers")
    
    # Analyze sentiment
    results = analyzer.analyze_tweets()
    print(f"\nSentiment Analysis Results:")
    print(f"  Bullish Score: {results['bullish_score']}%")
    print(f"  Bearish Score: {results['bearish_score']}%")
    print(f"  Overall: {results['overall_sentiment']}")


def example_2_market_prediction():
    """Example 2: Get market prediction based on influencer sentiment"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Market Prediction from Influencer Tweets")
    print("="*70)
    
    analyzer = SocialMediaAnalyzer()
    
    # Fetch and analyze
    analyzer.fetch_influencer_tweets()
    analyzer.analyze_tweets()
    prediction = analyzer.get_market_prediction()
    
    print(f"\nMarket Prediction:")
    print(f"  Recommended Signal: {prediction['recommended_signal']}")
    print(f"  Confidence: {prediction['confidence_percentage']}%")
    print(f"  Action: {prediction['action_recommendation']}")
    print(f"\nNifty 50 Impact Level: {prediction['nifty_impact_level']}")


def example_3_detailed_analysis():
    """Example 3: Detailed analysis of each tweet"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Detailed Tweet-by-Tweet Analysis")
    print("="*70)
    
    analyzer = SocialMediaAnalyzer()
    analyzer.fetch_influencer_tweets()
    analyzer.analyze_tweets()
    
    analysis = analyzer.analysis_results
    print(f"\nAnalyzed {analysis['tweet_count']} tweets:\n")
    
    for i, tweet in enumerate(analysis['analysis'][:5], 1):
        print(f"\n{i}. {tweet['name']} (@{tweet['user']})")
        print(f"   Tweet: {tweet['text']}")
        print(f"   Sentiment: {tweet['sentiment']['sentiment_type']} ({tweet['sentiment']['sentiment_score']:.1f}%)")
        print(f"   Impact: {tweet['impact']['impact_type']} (Strength: {tweet['impact']['impact_strength']:.2f})")
        
        if tweet['impact']['nifty_related']:
            print(f"   ⚠️  NIFTY RELATED")
        if tweet['impact']['global_impact']:
            print(f"   🌍 GLOBAL IMPACT")


def example_4_real_time_monitoring():
    """Example 4: Real-time influencer monitoring loop"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Real-Time Influencer Monitoring")
    print("="*70)
    print("\nNote: In production, this would run in a continuous loop")
    
    analyzer = SocialMediaAnalyzer()
    
    # Simulate multiple checks
    for check_num in range(1, 4):
        print(f"\n--- Check #{check_num} at {datetime.now().strftime('%H:%M:%S')} ---")
        
        # Fetch fresh tweets
        analyzer.fetch_influencer_tweets()
        analyzer.analyze_tweets()
        pred = analyzer.get_market_prediction()
        
        print(f"  Overall Sentiment: {analyzer.analysis_results['overall_sentiment']}")
        print(f"  Prediction: {pred['recommended_signal']} (Confidence: {pred['confidence_percentage']}%)")


def example_5_with_api():
    """Example 5: Using real Twitter API (requires credentials)"""
    print("\n" + "="*70)
    print("EXAMPLE 5: Real Twitter API Integration")
    print("="*70)
    print("""
To use real Twitter API:

1. Get Twitter API credentials:
   - Visit: https://developer.twitter.com/
   - Create an app in Developer Portal
   - Get API Key, API Secret, Access Token, Access Secret

2. Set environment variables:
   export TWITTER_API_KEY=your_key
   export TWITTER_API_SECRET=your_secret
   export TWITTER_ACCESS_TOKEN=your_token
   export TWITTER_ACCESS_TOKEN_SECRET=your_token_secret

3. Use in code:
   analyzer = SocialMediaAnalyzer(
       api_key=your_key,
       api_secret=your_secret,
       access_token=your_token,
       access_token_secret=your_token_secret
   )

4. The analyzer will automatically fetch real tweets instead of samples.
""")


def example_6_filter_by_tier():
    """Example 6: Filter tweets by influencer tier"""
    print("\n" + "="*70)
    print("EXAMPLE 6: Filter Tweets by Influencer Tier")
    print("="*70)
    
    analyzer = SocialMediaAnalyzer()
    analyzer.fetch_influencer_tweets()
    analyzer.analyze_tweets()
    
    analysis = analyzer.analysis_results
    
    print(f"\nInfluencer Tiers Detected:")
    print("="*70)
    
    for tier in ["CRITICAL", "HIGH", "MEDIUM"]:
        tweets_from_tier = [a for a in analysis['analysis'] if a['influence'] == tier]
        count = len(tweets_from_tier)
        
        if count > 0:
            bullish = sum(1 for a in tweets_from_tier if a['sentiment']['sentiment_type'] == 'BULLISH')
            bearish = sum(1 for a in tweets_from_tier if a['sentiment']['sentiment_type'] == 'BEARISH')
            
            print(f"\n{tier} Influence ({count} tweets):")
            print(f"  Bullish: {bullish} | Bearish: {bearish}")
            
            if tweets_from_tier:
                print(f"  Example: {tweets_from_tier[0]['name']}")


def example_7_combined_analysis():
    """Example 7: Combined with technical analysis"""
    print("\n" + "="*70)
    print("EXAMPLE 7: Social Sentiment + Technical Analysis")
    print("="*70)
    
    print("""
In a real scenario, you would combine:

from main import NiftyAnalyzer
analyzer = NiftyAnalyzer()

# Get technical analysis results
analyzer.run_analysis()

# Check technical prediction
technical_signal = analyzer.results['ce_pe_prediction']['signal']
technical_conf = analyzer.results['ce_pe_prediction']['confidence']

# Get social media prediction
social_analyzer = SocialMediaAnalyzer()
social_analyzer.fetch_influencer_tweets()
social_analyzer.analyze_tweets()
social_pred = social_analyzer.get_market_prediction()
social_signal = social_pred['recommended_signal']

# Compare and combine
if technical_signal == social_pred['recommended_signal']:
    final_confidence = (technical_conf + social_pred['confidence_percentage']) / 2
    print(f"🎯 STRONG SIGNAL: Both technical and social indicators align!")
    print(f"   Signal: {technical_signal}")
    print(f"   Combined Confidence: {final_confidence}%")
else:
    print(f"⚠️  DIVERGENCE DETECTED")
    print(f"   Technical: {technical_signal} ({technical_conf}% confidence)")
    print(f"   Social: {social_signal} ({social_pred['confidence_percentage']}% confidence)")
    print(f"   Action: Wait for confirmation or investigate further")
""")


def example_8_trading_recommendations():
    """Example 8: Generate trading recommendations"""
    print("\n" + "="*70)
    print("EXAMPLE 8: Trading Recommendations from Social Sentiment")
    print("="*70)
    
    analyzer = SocialMediaAnalyzer()
    analyzer.fetch_influencer_tweets()
    analyzer.analyze_tweets()
    pred = analyzer.get_market_prediction()
    
    print(f"\n🤖 TRADING RECOMMENDATION")
    print("="*70)
    
    signal = pred['recommended_signal']
    confidence = pred['confidence_percentage']
    
    if signal == "CE":
        print(f"Direction: 📈 BULLISH (from social sentiment)")
    elif signal == "PE":
        print(f"Direction: 📉 BEARISH (from social sentiment)")
    else:
        print(f"Direction: ➡️  NEUTRAL (mixed signals)")
    
    print(f"Confidence Level: {confidence}%")
    print(f"Recommendation: {pred['action_recommendation']}")
    
    print(f"\nKey Factors:")
    for theme in pred.get('key_themes', []):
        print(f"  • {theme}")
    
    print(f"\nRisk Level:")
    if confidence > 75:
        print(f"  LOW RISK - Strong influencer consensus")
    elif confidence > 60:
        print(f"  MEDIUM RISK - Moderate influencer agreement")
    else:
        print(f"  HIGH RISK - Mixed influencer opinions")


def main():
    """Run selected examples"""
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║        SOCIAL MEDIA INFLUENCER SENTIMENT ANALYSIS - EXAMPLES              ║
║                 Track Market Influencers & Predict Movements               ║
╚════════════════════════════════════════════════════════════════════════════╝

Usage: python social_media_analyzer_examples.py [example_number]

Examples:
  1. Basic influencer sentiment analysis
  2. Market prediction from tweets
  3. Detailed tweet-by-tweet analysis
  4. Real-time influencer monitoring
  5. Twitter API integration guide
  6. Filter tweets by influencer tier
  7. Combined technical + social analysis
  8. Trading recommendations from sentiment

Run: python social_media_analyzer_examples.py 1
""")
    
    if len(sys.argv) < 2:
        print("Run with example number 1-8 as argument")
        return
    
    example_num = sys.argv[1]
    
    examples = {
        '1': example_1_basic_sentiment,
        '2': example_2_market_prediction,
        '3': example_3_detailed_analysis,
        '4': example_4_real_time_monitoring,
        '5': example_5_with_api,
        '6': example_6_filter_by_tier,
        '7': example_7_combined_analysis,
        '8': example_8_trading_recommendations,
    }
    
    if example_num in examples:
        examples[example_num]()
    else:
        print(f"Invalid example: {example_num}")
        print("Valid options: 1-8")


if __name__ == "__main__":
    main()
