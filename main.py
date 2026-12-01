from fastapi import FastAPI, Query
from delta_api import get_products, get_tickers

app = FastAPI()


@app.get("/")
def home():
    return {"status": "running"}


@app.get("/market-summary")
def market_summary():

    tickers = get_tickers()

    return {
        "total_tickers": len(
            tickers.get("result", [])
        ),
        "sample_data":
            tickers.get("result", [])[:10]
    }


@app.get("/market-intelligence")
def market_intelligence():

    tickers = get_tickers()

    data = tickers.get("result", [])

    return {
        "total_markets": len(data),
        "markets": data[:50]
    }
@app.get("/market-insights")
def market_insights():

    tickers = get_tickers()
    data = tickers.get("result", [])

    option_count = 0
    futures_count = 0

    high_volume = []

    for item in data:

        contract_type = item.get(
            "contract_type", ""
        )

        if "option" in contract_type:
            option_count += 1

        if "future" in contract_type:
            futures_count += 1

        volume = float(
            item.get("volume", 0)
        )

        symbol = item.get("symbol", "")

        high_volume.append({
            "symbol": symbol,
            "volume": volume
        })

    high_volume = sorted(
        high_volume,
        key=lambda x: x["volume"],
        reverse=True
    )[:10]

    return {
        "total_markets": len(data),
        "options_contracts": option_count,
        "futures_contracts": futures_count,
        "top_volume_markets": high_volume
    }
@app.get("/market-snapshot")
def market_snapshot():

    tickers = get_tickers()
    data = tickers.get("result", [])

    top_volume = []

    for item in data:

        symbol = item.get("symbol")

        volume = float(
            item.get("volume", 0)
        )

        top_volume.append({
            "symbol": symbol,
            "volume": volume
        })

    top_volume = sorted(
        top_volume,
        key=lambda x: x["volume"],
        reverse=True
    )[:10]

    return {
        "total_markets": len(data),
        "top_volume": top_volume
    }
@app.get("/opportunity-scanner")
def opportunity_scanner():

    tickers = get_tickers()
    data = tickers.get("result", [])

    opportunities = []

    for item in data:

        symbol = item.get("symbol")

        volume = float(
            item.get("volume", 0)
        )

        oi = float(
            item.get("oi", 0)
        )

        funding = float(
            item.get("funding_rate", 0)
        )

        opportunities.append({
            "symbol": symbol,
            "volume": volume,
            "open_interest": oi,
            "funding_rate": funding
        })

    opportunities = sorted(
        opportunities,
        key=lambda x: x["volume"],
        reverse=True
    )[:20]

    return {
        "opportunities": opportunities
    }
@app.get("/ai-context")
def ai_context():

    tickers = get_tickers()
    data = tickers.get("result", [])

    highest_volume = None
    highest_volume_value = 0

    highest_oi = None
    highest_oi_value = 0

    for item in data:

        volume = float(item.get("volume", 0))
        oi = float(item.get("oi", 0))

        if volume > highest_volume_value:
            highest_volume_value = volume
            highest_volume = item.get("symbol")

        if oi > highest_oi_value:
            highest_oi_value = oi
            highest_oi = item.get("symbol")

    return {
    "total_markets": len(data),
    "highest_volume_market": highest_volume,
    "highest_open_interest_market": highest_oi,
    "market_type": "options_and_futures",
    "exchange": "Delta"
}
@app.get("/advisor")
def advisor():

    context = ai_context()
    sentiment = market_sentiment()

    return {
        "status": "ready",
        "context": context,
        "sentiment": sentiment
    }
@app.get("/market-sentiment")
def market_sentiment():

    tickers = get_tickers()
    data = tickers.get("result", [])

    bullish = []
    bearish = []

    for item in data:

        symbol = item.get("symbol")

        funding = float(
            item.get("funding_rate", 0)
        )

        if funding > 0:
            bullish.append(symbol)

        elif funding < 0:
            bearish.append(symbol)

    return {
        "bullish_markets": bullish[:10],
        "bearish_markets": bearish[:10]
    }
from fastapi import Query


@app.get("/strategy-recommendation")
def strategy_recommendation(
    capital: int = Query(100000),
    risk: str = Query("medium"),
    duration: str = Query("swing")
):

    if risk == "low":

        return {
            "capital": capital,
            "risk": risk,
            "duration": duration,
            "market": "BTCUSDT",
            "strategy": "Bull Call Spread",
            "bias": "Bullish",
            "reason": "Defined risk strategy"
        }

    if risk == "medium":

        return {
            "capital": capital,
            "risk": risk,
            "duration": duration,
            "market": "BTCUSDT",
            "strategy": "Long Futures",
            "bias": "Bullish",
            "reason": "Moderate risk directional trade"
        }

    if risk == "high":

        return {
            "capital": capital,
            "risk": risk,
            "duration": duration,
            "market": "BTCUSDT",
            "strategy": "Leveraged Futures",
            "bias": "Bullish",
            "reason": "Aggressive risk profile"
        }

    return {
        "capital": capital,
        "risk": risk,
        "duration": duration,
        "strategy": "No Trade"
    }
@app.get("/recommend")
def recommend(
    capital: int = Query(100000),
    risk: str = Query("medium"),
    duration: str = Query("swing")
):

    sentiment = market_sentiment()

    bullish = sentiment["bullish_markets"]
    bearish = sentiment["bearish_markets"]

    market = "BTCUSDT"

    if len(bullish) > 0:
        market = bullish[0]

    if risk == "low":
        strategy = "Bull Call Spread"

    elif risk == "medium":
        strategy = "Long Futures"

    else:
        strategy = "Leveraged Futures"

    return {
        "market": market,
        "strategy": strategy,
        "risk": risk,
        "capital": capital,
        "duration": duration
    }
@app.get("/market-health")
def market_health():

    tickers = get_tickers()
    data = tickers.get("result", [])

    total_volume = 0
    positive_funding = 0
    negative_funding = 0

    for item in data:

        total_volume += float(
            item.get("volume", 0)
        )

        funding = float(
            item.get("funding_rate", 0)
        )

        if funding > 0:
            positive_funding += 1

        elif funding < 0:
            negative_funding += 1

    return {
        "total_markets": len(data),
        "positive_funding_markets":
            positive_funding,
        "negative_funding_markets":
            negative_funding,
        "total_volume":
            round(total_volume, 2)
    }
@app.get("/smart-recommendation")
def smart_recommendation(
    capital: int = Query(100000),
    risk: str = Query("medium")
):

    health = market_health()

    positive = health["positive_funding_markets"]
    negative = health["negative_funding_markets"]

    if positive > negative:

        if risk == "low":

            return {
                "strategy": "Bull Call Spread",
                "market_view": "Bullish",
                "capital": capital
            }

        if risk == "medium":

            return {
                "strategy": "Long Futures",
                "market_view": "Bullish",
                "capital": capital
            }

        return {
            "strategy": "Leveraged Long Futures",
            "market_view": "Bullish",
            "capital": capital
        }

    return {
        "strategy": "No Trade",
        "market_view": "Unclear"
    }
@app.get("/market-score")
def market_score():

    health = market_health()

    positive = health["positive_funding_markets"]
    negative = health["negative_funding_markets"]

    score = positive - negative

    if score > 0:

        sentiment = "Bullish"

    elif score < 0:

        sentiment = "Bearish"

    else:

        sentiment = "Neutral"

    return {
        "market_score": score,
        "sentiment": sentiment
    }
@app.get("/asset-ranking")
def asset_ranking():

    tickers = get_tickers()
    data = tickers.get("result", [])

    rankings = []

    for item in data:

        symbol = item.get("symbol")

        volume = float(
            item.get("volume", 0)
        )

        oi = float(
            item.get("oi", 0)
        )

        rankings.append({
            "symbol": symbol,
            "score": volume + oi
        })

    rankings = sorted(
        rankings,
        key=lambda x: x["score"],
        reverse=True
    )[:10]

    return {
        "top_assets": rankings
    }
@app.get("/strategy-advisor")
def strategy_advisor(
    capital: int = Query(100000),
    risk: str = Query("medium"),
    duration: str = Query("5days"),
    goal: str = Query("growth")
):

    core = core_assets()

    selected_asset = core["core_assets"][0]["symbol"]

    analysis = market_analysis()

    btc_info = btc_analysis()

    trend_info = trend_analysis()

    score_info = market_score()

    # Base Strategy from BTC market structure

    strategy = "No Trade"

    if btc_info["sentiment"] == "Strong Bullish":
        strategy = "Long Futures"

    elif btc_info["sentiment"] == "Weak Bullish":
        strategy = "Bull Call Spread"

    elif btc_info["sentiment"] == "Bearish":
        strategy = "Protective Put"

    # User goal adjustments

    if goal == "income":
        strategy = "Covered Call"

    elif goal == "hedge":
        strategy = "Protective Put"

    elif goal == "speculation":

        if btc_info["sentiment"] in [
            "Strong Bullish",
            "Weak Bullish"
        ]:
            strategy = "Leveraged Futures"

    # Risk adjustments

    if risk == "low":

        if strategy in [
            "Long Futures",
            "Leveraged Futures"
        ]:
            strategy = "Bull Call Spread"

    elif risk == "high":

        if btc_info["sentiment"] in [
            "Strong Bullish",
            "Weak Bullish"
        ]:
            strategy = "Leveraged Futures"

    return {
        "recommended_asset": selected_asset,
        "market_score": score_info["market_score"],
        "market_sentiment": score_info["sentiment"],
        "btc_sentiment": btc_info["sentiment"],
        "trend_analysis": trend_info,
        "strategy": strategy,
        "reason": analysis["analysis"],
        "capital": capital,
        "risk": risk,
        "duration": duration,
        "goal": goal
    }
@app.get("/major-assets")
def major_assets():

    tickers = get_tickers()
    data = tickers.get("result", [])

    assets = []

    for item in data:

        symbol = item.get("symbol", "")

        if symbol in ["BTCUSDT", "ETHUSDT"]:

            assets.append({
                "symbol": symbol,
                "volume": item.get("volume"),
                "oi": item.get("oi"),
                "funding_rate": item.get("funding_rate")
            })

    return {
        "assets": assets
    }
@app.get("/market-leader")
def market_leader():

    ranking = asset_ranking()

    leader = ranking["top_assets"][0]

    return {
        "leader": leader["symbol"],
        "score": leader["score"]
    }
@app.get("/market-context")
def market_context():

    return {
        "health": market_health(),
        "score": market_score(),
        "leader": market_leader(),
        "ranking": asset_ranking(),
        "sentiment": market_sentiment()
    }
@app.get("/core-assets")
def core_assets():

    ranking = asset_ranking()

    allowed = [
        "BTCUSDT",
        "ETHUSDT",
        "SOLUSDT",
        "XRPUSDT",
        "DOGEUSDT"
    ]

    filtered = []

    for item in ranking["top_assets"]:

        if item["symbol"] in allowed:
            filtered.append(item)

    return {
        "core_assets": filtered
    }
@app.get("/market-analysis")
def market_analysis():

    score = market_score()

    core = core_assets()

    top_asset = core["core_assets"][0]["symbol"]

    return {
        "top_asset": top_asset,
        "market_score": score["market_score"],
        "market_sentiment": score["sentiment"],
        "analysis":
        f"{top_asset} is the strongest core asset "
        f"under current market conditions."
    }
@app.get("/trend-analysis")
def trend_analysis():

    assets = major_assets()

    trends = []

    for asset in assets["assets"]:

        symbol = asset["symbol"]

        funding = float(
            asset.get("funding_rate", 0)
        )

        if funding > 0:
            trend = "Bullish"

        elif funding < 0:
            trend = "Bearish"

        else:
            trend = "Neutral"

        trends.append({
            "symbol": symbol,
            "trend": trend,
            "funding_rate": funding
        })

    return {
        "trends": trends
    }
@app.get("/btc-data")
def btc_data():

    tickers = get_tickers()
    data = tickers.get("result", [])

    for item in data:

        if item.get("symbol") == "BTCUSDT":

            return item

    return {
        "error": "BTC not found"
    }

@app.get("/btc-analysis")
def btc_analysis():

    btc = btc_data()

    funding = float(
        btc.get("funding_rate", 0)
    )

    oi_change = float(
        btc.get("oi_change_usd_6h", 0)
    )

    sentiment = "Neutral"

    if funding > 0 and oi_change > 0:
        sentiment = "Strong Bullish"

    elif funding > 0 and oi_change < 0:
        sentiment = "Weak Bullish"

    elif funding < 0 and oi_change < 0:
        sentiment = "Bearish"

    return {
        "symbol": btc.get("symbol", "BTCUSDT"),
        "funding_rate": funding,
        "oi_change_6h": oi_change,
        "sentiment": sentiment
    }

@app.get("/btc-levels")
def btc_levels():

    btc = btc_data()

    current_price = float(
        btc.get("mark_price", 0)
    )

    day_high = float(
        btc.get("high", 0)
    )

    day_low = float(
        btc.get("low", 0)
    )

    support = day_low

    resistance = day_high

    return {
        "symbol": "BTCUSDT",
        "current_price": current_price,
        "support": support,
        "resistance": resistance,
        "range": resistance - support
    }

@app.get("/ai-market-context")
def ai_market_context(
    capital: int = 100000,
    risk: str = "medium",
    duration: str = "5days",
    goal: str = "growth"
):

    advisor = strategy_advisor(
        capital=capital,
        risk=risk,
        duration=duration,
        goal=goal
    )

    return {
        "market_context": advisor
    }
@app.get("/ai-prompt")
def ai_prompt(
    capital: int = 100000,
    risk: str = "medium",
    duration: str = "5days",
    goal: str = "growth"
):

    context = ai_market_context(
        capital=capital,
        risk=risk,
        duration=duration,
        goal=goal
    )

    market = context["market_context"]

    btc_levels_info = btc_levels()

    prompt = f"""
You are a professional crypto derivatives trader.

Your task is to analyze the market context and recommend the SINGLE BEST trading opportunity.

USER PROFILE

Capital: {capital}
Risk Appetite: {risk}
Holding Duration: {duration}
Investment Goal: {goal}

MARKET CONTEXT

Recommended Asset:
{market['recommended_asset']}

Market Sentiment:
{market['market_sentiment']}

BTC Sentiment:
{market['btc_sentiment']}

Market Score:
{market['market_score']}

Current Strategy Engine Suggestion:
{market['strategy']}

Reasoning From Strategy Engine:
{market['reason']}

BTC PRICE LEVELS

Current BTC Price:
{btc_levels_info['current_price']}

Support:
{btc_levels_info['support']}

Resistance:
{btc_levels_info['resistance']}

Trading Range:
{btc_levels_info['range']}

IMPORTANT INSTRUCTIONS

You are NOT required to follow the strategy engine.

You may agree OR disagree with the strategy suggestion.

Use the provided market context and BTC analysis to determine the best opportunity.

If market conditions are poor, recommend NO TRADE.

RESPONSE FORMAT

1. Market Assessment
2. Recommended Asset
3. Recommended Strategy
4. Entry Plan
5. Stop Loss / Risk Level
6. Profit Targets
7. Reasons Supporting The Trade
8. What Could Invalidate The Trade
9. Confidence Score (0-100%)
10. Final Verdict

The response should be concise, practical, and focused on execution.
    """

    return {
        "prompt": prompt
    }
@app.get("/chat-request")
def chat_request(
    capital: int = 100000,
    risk: str = "medium",
    duration: str = "5days",
    goal: str = "growth"
):

    context = ai_market_context(
        capital=capital,
        risk=risk,
        duration=duration,
        goal=goal
    )

    prompt_result = ai_prompt(
        capital=capital,
        risk=risk,
        duration=duration,
        goal=goal
    )

    return {
        "market_context": context["market_context"],
        "ai_prompt": prompt_result["prompt"]
    }
@app.get("/ai-advisor")
def ai_advisor(
    capital: int = 100000,
    risk: str = "medium",
    duration: str = "5days",
    goal: str = "growth"
):

    request_data = chat_request(
        capital=capital,
        risk=risk,
        duration=duration,
        goal=goal
    )

    return {
        "status": "AI Ready",
        "market_context": request_data["market_context"],
        "prompt_for_llm": request_data["ai_prompt"]
    }