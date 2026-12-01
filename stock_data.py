import yfinance as yf
from datetime import datetime


def safe_value(value):
    try:
        if value is None:
            return None

        if hasattr(value, "item"):
            value = value.item()

        if isinstance(value, float) and value != value:
            return None

        return value

    except Exception:
        return None


def fetch_company_data(ticker_symbol):

    ticker_symbol = ticker_symbol.strip().upper()

    if not ticker_symbol:
        raise ValueError("Ticker symbol cannot be empty.")

    stock = yf.Ticker(ticker_symbol)

    info = stock.info or {}

    # Historical price data
    hist = stock.history(period="1y")

    history = []

    if hist is not None and not hist.empty:

        for date, row in hist.tail(250).iterrows():

            history.append({
                "date": date.strftime("%Y-%m-%d"),
                "close": safe_value(row["Close"])
            })

    # Company metrics
    metrics = {

        "market_cap": safe_value(
            info.get("marketCap")
        ),

        "trailing_pe": safe_value(
            info.get("trailingPE")
        ),

        "forward_pe": safe_value(
            info.get("forwardPE")
        ),

        "peg_ratio": safe_value(
            info.get("pegRatio")
        ),

        "revenue_growth": safe_value(
            info.get("revenueGrowth")
        ),

        "profit_margin": safe_value(
            info.get("profitMargins")
        ),

        "dividend_yield": safe_value(
            info.get("dividendYield")
        ),

        "52_week_high": safe_value(
            info.get("fiftyTwoWeekHigh")
        ),

        "52_week_low": safe_value(
            info.get("fiftyTwoWeekLow")
        ),

        "analyst_target_mean": safe_value(
            info.get("targetMeanPrice")
        ),

        "analyst_rating": safe_value(
            info.get("recommendationKey")
        ),

        "current_price": safe_value(
            info.get("currentPrice")
            or info.get("regularMarketPrice")
        )
    }

    # Financial statements
    def convert_statement(statement):

        if statement is None or statement.empty:
            return {}

        return statement.iloc[:, :4].to_dict()

    try:
        news_items = stock.news or []
    except Exception:
        news_items = []

    news = []

    for item in news_items[:8]:

        content = item.get("content", item)

        title = content.get("title")

        summary = (
            content.get("summary")
            or content.get("description")
        )

        publisher = content.get("publisher")

        if isinstance(content.get("provider"), dict):
            publisher = content["provider"].get("displayName")

        url = content.get("link")

        if isinstance(content.get("canonicalUrl"), dict):
            url = content["canonicalUrl"].get("url")

        if title:

            news.append({
                "title": title,
                "summary": summary,
                "publisher": publisher,
                "url": url
            })

    return {

        "ticker": ticker_symbol,

        "name": (
            info.get("longName")
            or info.get("shortName")
            or ticker_symbol
        ),

        "sector": info.get("sector"),

        "industry": info.get("industry"),

        "currency": info.get("currency"),

        "exchange": info.get("exchange"),

        "description": info.get("longBusinessSummary"),

        "metrics": metrics,

        "history": history,

        "financial_statements": {

            "income_statement": convert_statement(
                stock.income_stmt
            ),

            "balance_sheet": convert_statement(
                stock.balance_sheet
            ),

            "cash_flow": convert_statement(
                stock.cashflow
            )
        },

        "news": news,

        "data_timestamp": datetime.utcnow().isoformat(),

        "source": "Yahoo Finance via yfinance"
    }
