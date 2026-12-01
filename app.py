import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from stock_data import fetch_company_data
from research_team import run_research_team
from config import PROVIDER_DEFAULTS

st.set_page_config(
    page_title="Stock Research AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Stock Research AI")
st.caption("Educational company research powered by AI")

with st.sidebar:
    st.header("Research Settings")

    ticker = st.text_input("Company ticker", "AAPL").strip().upper()

    provider = st.selectbox(
        "AI Provider",
        list(PROVIDER_DEFAULTS.keys())
    )

    model = st.text_input(
        "Model",
        PROVIDER_DEFAULTS[provider]["model"]
    )

    ollama_url = None

    if provider == "Ollama":
        ollama_url = st.text_input(
            "Ollama URL",
            "http://localhost:11434"
        )

if st.button("🔍 Run Research", type="primary"):
    if not ticker:
        st.warning("Enter a ticker symbol.")
    else:
        with st.spinner("Research team is working..."):
            try:
                company_data = fetch_company_data(ticker)

                report = run_research_team(
                    company_data,
                    provider,
                    model,
                    ollama_url
                )

                st.session_state["data"] = company_data
                st.session_state["report"] = report

            except Exception as error:
                st.error(f"Error: {error}")

data = st.session_state.get("data")
report = st.session_state.get("report")

if data:

    st.header(
        f"{data['name']} ({data['ticker']})"
    )

    st.write(
        f"Sector: {data.get('sector', 'N/A')}"
    )

    metrics = data.get("metrics", {})

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Market Cap",
        metrics.get("market_cap", "N/A")
    )

    col2.metric(
        "Trailing P/E",
        metrics.get("trailing_pe", "N/A")
    )

    col3.metric(
        "Revenue Growth",
        metrics.get("revenue_growth", "N/A")
    )

    col4.metric(
        "Profit Margin",
        metrics.get("profit_margin", "N/A")
    )

    history = data.get("history", [])

    if history:

        df = pd.DataFrame(history)

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=df["date"],
                y=df["close"],
                mode="lines",
                name="Closing Price"
            )
        )

        fig.update_layout(
            title="Historical Price Chart",
            height=400
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    if report:

        st.header("🧠 AI Research Report")

        st.markdown(report)

        st.download_button(
            "Download Research Report",
            report,
            file_name=f"{ticker}_research.md"
        )

        st.warning(
            "AI-generated research may contain errors. "
            "This project is educational and does not provide "
            "financial recommendations."
        )

else:

    st.info(
        "Enter a company ticker and click Run Research "
        "to begin."
    )
