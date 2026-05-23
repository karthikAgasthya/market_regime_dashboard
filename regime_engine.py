def classify_market(score):

    if score >= 80:
        return "🟢 Bullish Expansion"

    elif score >= 65:
        return "🟢 Accumulation"

    elif score >= 45:
        return "🟡 Sideways / Transition"

    elif score >= 30:
        return "🟠 Distribution"

    else:
        return "🔴 Bearish Breakdown"