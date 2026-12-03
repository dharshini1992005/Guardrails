import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AI Safety Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Safety Dashboard")

st.success(
    "✅ Real-Time Monitoring of Guardrail Events"
)

if st.button("🔄 Refresh Dashboard"):
    st.rerun()

try:

    df = pd.read_csv(
        "logs/security_logs.txt",
        sep="|",
        names=[
            "timestamp",
            "event_type",
            "details"
        ]
    )

    df["event_type"] = (
        df["event_type"]
        .astype(str)
        .str.strip()
    )

    security_score = max(
        100 - len(df) * 5,
        0
    )

    st.subheader("📈 Security Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Events",
        len(df)
    )

    col2.metric(
        "Unique Event Types",
        df["event_type"].nunique()
    )

    col3.metric(
        "Security Score",
        f"{security_score}%"
    )

    st.divider()

    prompt_count = (
        df["event_type"] ==
        "PROMPT_INJECTION"
    ).sum()

    toxic_count = (
        df["event_type"] ==
        "TOXIC_INPUT"
    ).sum()

    pii_count = (
        df["event_type"] ==
        "PII_DETECTED"
    ).sum()

    domain_count = (
        df["event_type"] ==
        "DOMAIN_VIOLATION"
    ).sum()

    output_count = (
        df["event_type"] ==
        "OUTPUT_TOXICITY"
    ).sum()

    hallucination_count = (
        df["event_type"] ==
        "HALLUCINATION_RISK"
    ).sum()

    st.subheader("🛡️ Violation Counters")

    c1, c2, c3 = st.columns(3)
    c4, c5, c6 = st.columns(3)

    c1.metric(
        "Prompt Injection",
        prompt_count
    )

    c2.metric(
        "Toxic Inputs",
        toxic_count
    )

    c3.metric(
        "PII Detections",
        pii_count
    )

    c4.metric(
        "Domain Violations",
        domain_count
    )

    c5.metric(
        "Output Violations",
        output_count
    )

    c6.metric(
        "Hallucination Risks",
        hallucination_count
    )

    st.divider()

    st.subheader("📄 Security Event Logs")

    st.dataframe(
        df,
        use_container_width=True
    )

    event_counts = (
        df["event_type"]
        .value_counts()
        .reset_index()
    )

    event_counts.columns = [
        "Event",
        "Count"
    ]

    colA, colB = st.columns(2)

    with colA:

        st.subheader("📊 Security Violations")

        fig_bar = px.bar(
            event_counts,
            x="Event",
            y="Count",
            color="Event",
            text="Count"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

    with colB:

        st.subheader("🥧 Distribution")

        fig_pie = px.pie(
            event_counts,
            names="Event",
            values="Count",
            hole=0.45
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

    st.subheader("🚨 Recent Alerts")

    st.dataframe(
        df.tail(5),
        use_container_width=True
    )

except Exception as e:

    st.error(
        f"Dashboard Error: {e}"
    )