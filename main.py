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