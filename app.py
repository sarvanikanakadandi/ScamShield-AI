from utils.database import (
    initialize_database,
    save_scan,
    get_all_scans,
    delete_all_scans
)
initialize_database()
import re
from workflow.scam_workflow import run_scam_workflow
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- SESSION STATE ----------------

if "history" not in st.session_state:

    st.session_state.history = get_all_scans()

    st.session_state.total_scans = len(
        st.session_state.history
    )

    st.session_state.safe_count = sum(
        1 for scan in st.session_state.history
        if scan["Status"] == "SAFE"
    )

    st.session_state.scam_count = sum(
        1 for scan in st.session_state.history
        if scan["Status"] in ["HIGH RISK", "SUSPICIOUS"]
    )


# ---------------- CUSTOM CSS ----------------


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080D1A;
    --sidebar: #0B1425;
    --card: #111F35;
    --border: #233B5C;
    --cyan: #00D4FF;
    --blue: #1677FF;
    --text: #EAF3FF;
    --muted: #91A6C5;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: radial-gradient(
        circle at 80% 0%,
        #142744 0%,
        #080D1A 48%
    );
    color: var(--text);
}

/* TOP HEADER */
header[data-testid="stHeader"] {
    background: #080D1A;
}

[data-testid="stToolbar"] {
    background: transparent;
}

/* MAIN CONTENT */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0D1A30,
        #080F1D
    );
    border-right: 1px solid #203653;
}

[data-testid="stSidebar"] * {
    color: #DCEAFF;
}

[data-testid="stSidebar"] hr {
    border-color: #29405F;
}

/* SIDEBAR RADIO NAVIGATION */
[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 10px;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #111F35;
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 9px 12px;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #1A3150;
    border-color: #00BCEB;
}

/* HEADINGS */
.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -1px;
}

.subtitle {
    color: #9DB2D0;
    font-size: 15px;
    margin-top: 8px;
    margin-bottom: 30px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #EAF4FF;
    margin-top: 28px;
    margin-bottom: 16px;
}

/* DASHBOARD STAT CARDS */
.stat-card {
    background: linear-gradient(
        145deg,
        #172B48,
        #101C30
    );
    padding: 23px;
    border-radius: 17px;
    border: 1px solid #294568;
    min-height: 135px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.18);
    transition: all 0.25s ease;
}

.stat-card:hover {
    transform: translateY(-5px);
    border-color: #00C8F0;
    box-shadow: 0 10px 30px rgba(0,195,255,0.12);
}

.stat-label {
    color: #A9BDD8;
    font-size: 14px;
    margin-top: 8px;
}

.stat-value {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 800;
    margin-top: 8px;
}

.stat-icon {
    font-size: 25px;
}

/* SCANNER PANEL */
.scan-box {
    background: linear-gradient(
        145deg,
        #152943,
        #0E1B2E
    );
    border: 1px solid #294568;
    padding: 25px;
    border-radius: 17px;
}

/* BUTTONS */
div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(
        100deg,
        #087CF0,
        #00C7DC
    );
    color: white;
    border: none;
    border-radius: 11px;
    padding: 11px 22px;
    font-weight: 700;
    transition: all 0.25s ease;
    box-shadow: 0 5px 18px rgba(0,150,255,0.18);
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 7px 22px rgba(0,190,255,0.3);
    color: white;
    border: 1px solid #69E5FF;
}

/* INPUT FIELDS */
.stTextArea textarea,
.stTextInput input {
    background: #0D192B !important;
    color: #FFFFFF !important;
    border: 1px solid #294568 !important;
    border-radius: 11px !important;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: #00C8F0 !important;
    box-shadow: 0 0 0 2px rgba(0,200,240,0.12);
}

/* SELECT BOX */
.stSelectbox div[data-baseweb="select"] {
    background: #111F35;
    border-radius: 10px;
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #172B48,
        #101C30
    );
    border: 1px solid #294568;
    padding: 17px;
    border-radius: 14px;
}
/* Highlight Risk Score */
.risk-score-card {
    background: linear-gradient(135deg, #102D4F, #123F68);
    border: 2px solid #00D4FF;
    border-radius: 16px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 0 18px rgba(0, 212, 255, 0.25);
    margin: 15px 0;
}

.risk-score-label {
    color: #9DEBFF;
    font-size: 18px;
    font-weight: 600;
}

.risk-score-value {
    color: #00E5FF;
    font-size: 48px;
    font-weight: 800;
    margin-top: 8px;
}

/* DATA TABLE */
div[data-testid="stDataFrame"] {
    border: 1px solid #294568;
    border-radius: 12px;
    overflow: hidden;
}

/* ALERTS */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* PROGRESS BAR */
.stProgress > div > div > div > div {
    background: linear-gradient(
        90deg,
        #087CF0,
        #00D4FF
    );
}

/* DIVIDERS */
hr {
    border-color: #263B57;
}

/* FOOTER */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 🛡️ ScamShield")
    st.caption("AI CYBERSECURITY PLATFORM")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Scam Scanner", "Scan History", "About"],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### 🟢 System Status")
    st.success("Interface Online")

    st.caption("ScamShield AI | Version 1.0")

# ---------------- DASHBOARD ----------------


if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Security Dashboard 🛡️</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Monitor suspicious activities and protect yourself from online threats.</div>',
        unsafe_allow_html=True
    )

    # Load saved scan records
    df = pd.DataFrame(st.session_state.history)

    if not df.empty:

        # Calculate live statistics
        total = len(df)
        safe = (df["Status"] == "SAFE").sum()
        suspicious = (df["Status"] == "SUSPICIOUS").sum()
        high_risk = (df["Status"] == "HIGH RISK").sum()

        # KPI Cards
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🔍</div>
                <div class="stat-label">Total Scans</div>
                <div class="stat-value">{total}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🟢</div>
                <div class="stat-label">Safe Scans</div>
                <div class="stat-value">{safe}</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">⚠️</div>
                <div class="stat-label">Suspicious</div>
                <div class="stat-value">{suspicious}</div>
            </div>
            """, unsafe_allow_html=True)

        with col4:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🚨</div>
                <div class="stat-label">High Risk</div>
                <div class="stat-value">{high_risk}</div>
            </div>
            """, unsafe_allow_html=True)

        # Security Overview
        st.markdown(
            '<div class="section-title">📊 Security Analytics</div>',
            unsafe_allow_html=True
        )

        chart1, chart2 = st.columns(2)

        # Risk Distribution
        with chart1:

            risk_data = pd.DataFrame({
                "Classification": ["SAFE", "SUSPICIOUS", "HIGH RISK"],
                "Count": [safe, suspicious, high_risk]
            })

            risk_data = risk_data[risk_data["Count"] > 0]

            fig1 = go.Figure(data=[
                go.Pie(
                    labels=risk_data["Classification"],
                    values=risk_data["Count"],
                    hole=0.55,
                    marker=dict(
                        colors=["#00D6A0", "#FFB547", "#FF5575"]
                    )
                )
            ])

            fig1.update_layout(
                title=dict(
                    text="Risk Distribution",
                    font=dict(color="#FFFFFF", size=20)
                ),
                template="plotly_dark",
                paper_bgcolor="#080F1F",
                plot_bgcolor="#080F1F",
                font=dict(color="#DCE8FF", family="Arial"),
                legend=dict(font=dict(color="#DCE8FF")),
                height=350
            )

            st.plotly_chart(fig1, use_container_width=True)

        # Scan Category Analysis
        with chart2:

            category_data = (
                df["Type"].value_counts().reset_index()
            )

            category_data.columns = ["Scan Type", "Count"]

            fig2 = go.Figure(data=[
                go.Bar(
                    x=category_data["Scan Type"],
                    y=category_data["Count"],
                    marker_color="#26B9D4"
                )
            ])

            fig2.update_layout(
    title=dict(
        text="Scans by Category",
        font=dict(color="#FFFFFF", size=20)
    ),
    template="plotly_dark",
    paper_bgcolor="#080F1F",
    plot_bgcolor="#080F1F",
    font=dict(color="#DCE8FF", family="Arial"),
    xaxis=dict(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#DCE8FF")
    ),
    yaxis=dict(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#DCE8FF")
    ),
    height=350
)

            st.plotly_chart(fig2, use_container_width=True)

        # Risk Score Trend
        st.markdown(
            '<div class="section-title">📈 Risk Score Analysis</div>',
            unsafe_allow_html=True
        )

        trend_df = df.copy()
        trend_df["Risk Score"] = pd.to_numeric(
            trend_df["Risk Score"], errors="coerce"
        )
        trend_df = trend_df.dropna(subset=["Risk Score"])
        trend_df = trend_df.reset_index(drop=True)

        if not trend_df.empty:

            fig3 = go.Figure()

            fig3.add_trace(go.Scatter(
                x=list(range(1, len(trend_df) + 1)),
                y=trend_df["Risk Score"],
                mode="lines+markers",
                line=dict(color="#26B9D4", width=3),
                marker=dict(size=8),
                name="Risk Score"
            ))

            fig3.update_layout(
                title="Risk Score Across Scans",
                paper_bgcolor="#080F1F",
                plot_bgcolor="#080F1F",
                font_color="#DCE8FF",
                xaxis_title="Scan Number",
                yaxis_title="Risk Score",
                yaxis=dict(range=[0, 100]),
                height=350
            )

            st.plotly_chart(fig3, use_container_width=True)

            avg_risk = trend_df["Risk Score"].mean()
            st.metric("Average Risk Score", f"{avg_risk:.1f}/100")

        # Recent Activity
        st.markdown(
            '<div class="section-title">🕒 Recent Scan Activity</div>',
            unsafe_allow_html=True
        )

        st.dataframe(
            df.tail(5).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No scan activity yet. Visit Scam Scanner to begin."
        )

        st.markdown(
            "Your security analytics will appear here after your first scan."
        )

    st.markdown("---")
    st.caption("🛡️ ScamShield AI | AI-Powered Cybersecurity Platform")

# ---------------- SCANNER ----------------

elif page == "Scam Scanner":

    st.markdown(
        '<div class="main-title">🔍 Scam Scanner</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Analyze suspicious messages, links and online content.</div>',
        unsafe_allow_html=True
    )

    scan_type = st.selectbox(
        "Select Scan Type",
        ["Message / SMS", "Website URL", "Job Offer"]
    )

    user_input = st.text_area(
        "Enter content for analysis",
        height=160,
        placeholder="Paste your suspicious message, website URL or job offer here..."
    )

    
    if st.button("🚀 Analyze Now"):

        if not user_input.strip():

            st.warning("Please enter content to analyze.")

        else:

            with st.spinner("🤖 ScamShield AI is investigating..."):

                result = run_scam_workflow(
                    scan_type,
                    user_input
                )

            # Check whether AI analysis failed
            if (
                not result
                or "analysis failed" in result.lower()
                or "temporarily unavailable" in result.lower()
            ):

                st.error("AI analysis could not be completed.")
                st.write(result)

            else:

                st.session_state.total_scans += 1

                
# Extract classification from the actual Classification line
                classification_match = re.search(
                    r"^\s*(?:\d+\.\s*)?Classification\s*:\s*(HIGH RISK|SUSPICIOUS|SAFE)\b",
                    result,
                    re.IGNORECASE | re.MULTILINE
                )

                if classification_match:
                    status = classification_match.group(1).upper()
                else:
                    status = "NEEDS REVIEW"

                # Update counters
                if status == "HIGH RISK":
                    st.session_state.scam_count += 1

                elif status == "SUSPICIOUS":
                    st.session_state.scam_count += 1

                elif status == "SAFE":
                    st.session_state.safe_count += 1


                # Extract risk score
                score_match = re.search(
                    r"risk\s*score\**\s*:\**\s*(\d{1,3})",
                    result,
                    re.IGNORECASE
                )

                risk = (
                    int(score_match.group(1))
                    if score_match else None
                )

            
                scan_time = datetime.now().strftime("%d-%m-%Y %H:%M")

                new_scan = {
                    "Time": scan_time,
                    "Type": scan_type,
                    "Status": status,
                    "Risk Score": risk
                }
                st.session_state.history.append(new_scan)

                save_scan(
                    scan_time,
                    scan_type,
                    status,
                    risk
                )

                st.divider()
                st.subheader("🛡️ ScamShield AI Analysis")

                if status == "HIGH RISK":
                    st.error("🚨 HIGH RISK CONTENT DETECTED")

                elif status == "SUSPICIOUS":
                    st.warning("⚠️ SUSPICIOUS CONTENT DETECTED")

                elif status == "SAFE":
                    st.success("🟢 Classified as SAFE")

                else:
                    st.info("Further review recommended.")

                if risk is not None:

                    st.markdown(
                        f"""
                        <div class="risk-score-card">
                            <div class="risk-score-label">
                            🛡️ AI RISK SCORE
                        </div>
                        <div class="risk-score-value">
                            {risk}/100
                        </div>
                    </div>
                 """,
                unsafe_allow_html=True
            )

                st.progress(max(0, min(risk, 100)) / 100)

                st.markdown("### Detailed Investigation")
                st.markdown(result)

                st.caption(
                    "AI-generated assessment. Verify suspicious "
                    "links independently before taking action."
                )



# ---------------- HISTORY ----------------


elif page == "Scan History":

    st.markdown(
        '<div class="main-title">📜 Scan History</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">View, filter and download your previous security scans.</div>',
        unsafe_allow_html=True
    )

    if st.session_state.history:

        df = pd.DataFrame(st.session_state.history)

        # Search and filters
        st.markdown("### 🔎 Search & Filters")

        col1, col2, col3 = st.columns(3)

        with col1:
            search_text = st.text_input(
                "Search scans",
                placeholder="Search scan type or status..."
            )

        with col2:
            category_filter = st.selectbox(
                "Scan Category",
                ["All", "Message / SMS", "Website URL", "Job Offer"]
            )

        with col3:
            risk_filter = st.selectbox(
                "Risk Classification",
                ["All", "SAFE", "SUSPICIOUS", "HIGH RISK"]
            )

        # Apply filters
        filtered_df = df.copy()

        if search_text:
            mask = (
                filtered_df["Type"].str.contains(
                    search_text, case=False, na=False
                )
                |
                filtered_df["Status"].str.contains(
                    search_text, case=False, na=False
                )
            )
            filtered_df = filtered_df[mask]

        if category_filter != "All":
            filtered_df = filtered_df[
                filtered_df["Type"] == category_filter
            ]

        if risk_filter != "All":
            filtered_df = filtered_df[
                filtered_df["Status"] == risk_filter
            ]

        # Results count

        
        st.metric(
            "Matching Scans",
            len(filtered_df)
        )

        # Display results
        st.markdown("### 📋 Scan Records")

        if not filtered_df.empty:

            st.dataframe(
                filtered_df.iloc[::-1],
                use_container_width=True,
                hide_index=True
            )

            # CSV Download
            csv_data = filtered_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download CSV Report",
                data=csv_data,
                file_name="ScamShield_Scan_Report.csv",
                mime="text/csv"
            )

        else:
            st.warning("No scans match your selected filters.")

        # Clear History
        st.markdown("---")

        if st.button("🗑️ Clear All History"):

            delete_all_scans()

            st.session_state.history = []
            st.session_state.total_scans = 0
            st.session_state.safe_count = 0
            st.session_state.scam_count = 0

            st.rerun()

    else:

        st.info("No previous scans available.")

        st.markdown(
            "Your scan records will appear here after analysis."
        )

# ---------------- ABOUT ----------------

elif page == "About":

    st.markdown(
        '<div class="main-title">About ScamShield AI 🛡️</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    ### AI-Powered Scam & Phishing Detection System

    ScamShield AI is designed to identify suspicious
    online activities and help users stay safe online.

    **Planned technologies**

    - Python
    - Streamlit
    - LangGraph
    - Google Gemini AI
    - Machine Learning
    - Natural Language Processing

    **Our mission**

    To make online communication safer through
    intelligent scam detection.
    """)

st.divider()

st.caption("🛡️ ScamShield AI | AI-Powered Cybersecurity Platform")
