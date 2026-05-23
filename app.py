import streamlit as st
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

from data_fetcher import fetch_index_data, fetch_vix
from indicators import calculate_indicators
from scoring_engine import calculate_market_score
from regime_engine import classify_market

st.set_page_config(page_title="Market Regime Dashboard", layout="wide")

st_autorefresh(interval=300000, key="refresh")

st.title("📊 Institutional Market Regime Dashboard")

symbol = st.sidebar.selectbox(
    "Select Index",
    {
        "Nifty 50": "^NSEI",
        "Bank Nifty": "^NSEBANK",
        "Sensex": "^BSESN"
    }
)

df = fetch_index_data(symbol=symbol)
vix = fetch_vix()

df = calculate_indicators(df)

score = calculate_market_score(df, vix)
regime = classify_market(score)

latest = df.iloc[-1]
latest_vix = vix.iloc[-1]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Market Score", f"{score}/100")
col2.metric("Market Regime", regime)
col3.metric("Latest Close", round(float(latest["Close"]), 2))
col4.metric("India VIX", round(float(latest_vix["Close"]), 2))

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df.index,
    y=df["Close"],
    name="Close"
))

fig.add_trace(go.Scatter(
    x=df.index,
    y=df["SMA20"],
    name="20 DMA"
))

fig.add_trace(go.Scatter(
    x=df.index,
    y=df["SMA50"],
    name="50 DMA"
))

fig.add_trace(go.Scatter(
    x=df.index,
    y=df["SMA200"],
    name="200 DMA"
))

fig.update_layout(
    title="Market Trend Structure",
    xaxis_title="Date",
    yaxis_title="Price",
    height=600
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Technical Snapshot")

snapshot = {
    "Indicator": [
        "Close",
        "20 DMA",
        "50 DMA",
        "200 DMA",
        "RSI",
        "MACD"
    ],
    "Value": [
        round(float(latest["Close"]), 2),
        round(float(latest["SMA20"]), 2),
        round(float(latest["SMA50"]), 2),
        round(float(latest["SMA200"]), 2),
        round(float(latest["RSI"]), 2),
        round(float(latest["MACD"]), 2)
    ]
}

st.table(snapshot)

st.subheader("Dashboard Interpretation")

if score >= 80:
    st.success("Strong bullish environment with momentum and trend confirmation.")
elif score >= 65:
    st.info("Accumulation phase detected. Trend improving.")
elif score >= 45:
    st.warning("Sideways or transition phase. Use caution.")
elif score >= 30:
    st.warning("Distribution phase detected. Weak participation.")
else:
    st.error("Bearish breakdown risk elevated.")