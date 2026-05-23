def calculate_market_score(df, vix_df):

    latest = df.iloc[-1]
    vix_latest = vix_df.iloc[-1]

    score = 0

    # Trend
    if latest["Close"] > latest["SMA20"]:
        score += 10

    if latest["Close"] > latest["SMA50"]:
        score += 20

    if latest["Close"] > latest["SMA200"]:
        score += 25

    # Momentum
    if latest["RSI"] > 60:
        score += 20
    elif latest["RSI"] > 50:
        score += 10

    # MACD
    if latest["MACD"] > latest["MACD_SIGNAL"]:
        score += 15

    # VIX Logic
    if vix_latest["Close"] < 14:
        score += 10
    elif vix_latest["Close"] > 20:
        score -= 10

    return max(0, min(score, 100))