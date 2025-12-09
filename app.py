import streamlit as st
import sys
import os

# Add the current directory to path so we can import backend
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.graph import app_graph

st.set_page_config(page_title="Argus Intelligence", layout="wide", page_icon="🛡️")

# --- ARGUS THEME CSS ---
st.markdown("""
<style>
    /* Dark Mode Global Overrides */
    .stApp {
        background-color: #020617;
        color: #e2e8f0;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
    }
    
    /* Headings */
    h1, h2, h3 {
        color: #fff !important;
        font-family: 'Helvetica Neue', sans-serif;
    }
    h1 span {
        color: #22d3ee; /* Cyan-400 */
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: #22d3ee !important;
    }
    
    /* Buttons */
    .stButton button {
        background-color: #0891b2;
        color: white;
        border: none;
        border-radius: 4px;
        transition: all 0.2s;
    }
    .stButton button:hover {
        background-color: #06b6d4;
    }
    
    /* Cards/Expander */
    .streamlit-expanderHeader {
        background-color: #1e293b;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.title("ARGUS INTELLIGENCE")
st.markdown("### **Multi-Agent Governance & Narrative Intelligence**")
st.markdown("---")

# --- SIDEBAR ---
with st.sidebar:
    st.header("Mission Configuration")
    project_topic = st.text_input("Target Topic / Scope", "Space Policy Development")
    uploaded_file = st.file_uploader("Upload Policy Intelligence (PDF/TXT)", type=["txt", "pdf"])
    
    st.markdown("---")
    st.caption("System Status: **ONLINE**")
    st.caption("Agent Net: **ACTIVE**")

# --- MAIN LOGIC ---
if st.button("INITIATE SCAN", type="primary"):
    # Input Processing
    if not uploaded_file and not project_topic:
        st.error("❌ Mission Aborted: No Intelligence Provided.")
    else:
        input_text = ""
        if uploaded_file is not None:
            try:
                input_text = uploaded_file.read().decode("utf-8")
            except:
                input_text = "Simulated extracted text from PDF..."
        else:
            input_text = f"Policy document regarding {project_topic}."

        # Initial State
        initial_state = {
            "input_text": input_text,
            "project_topic": project_topic,
            "ad8_evidence": [],
            "scout_report": {},
            "features": {},
            "match_score": 0.0
        }

        with st.status("🚀 Agents Deploying...", expanded=True) as status:
            st.write("📡 Auditor Agent: Scanning for AD-8 Hooks...")
            # In a real async UI we'd stream this, here we wait
            try:
                result = app_graph.invoke(initial_state)
                st.write("🌍 Scout Agent: Analyzing Narrative Landscape...")
                st.write("⚙️ CMI Engine: Calculating Capability Fit...")
                status.update(label="✅ Scan Complete", state="complete", expanded=False)
                
                # --- RESULTS DASHBOARD ---
                st.markdown("## Intelligence Report")
                
                # Top Level Metrics
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("CMI Match Score", f"{result['match_score']:.0f}/100")
                with col2:
                    st.metric("Evidence Count", len(result['ad8_evidence']))
                with col3:
                    sent = result['scout_report'].get('overall_sentiment', 0)
                    st.metric("Narrative Sentiment", f"{sent:.2f}")

                # Detailed Views
                col_left, col_right = st.columns([2, 1])
                
                with col_left:
                    st.subheader("📄 AD-8 Policy Analysis")
                    if result["ad8_evidence"]:
                        for item in result["ad8_evidence"]:
                            with st.expander(f"{item.get('Hook')} (Page {item.get('Citation')})"):
                                st.markdown(f"> *{item.get('Quote')}*")
                    else:
                        st.info("No specific hooks found.")

                with col_right:
                    st.subheader("🌐 Narrative Scout")
                    report = result['scout_report']
                    st.markdown(f"**Topic**: {report.get('topic')}")
                    for art in report.get("articles", []):
                        st.markdown(f"- [{art.get('title')}]({art.get('url')})")

                # Features Dump
                with st.expander("🛠 Raw Feature Data"):
                    st.json(result["features"])

            except Exception as e:
                status.update(label="❌ System Failure", state="error")
                st.error(f"Execution Error: {e}")
                import traceback
                st.code(traceback.format_exc())
