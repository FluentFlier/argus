import streamlit as st
import sys
import os

# Ensure we can import modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from gov_graph_system.graph import app_graph
except ImportError:
    # Use relative import if running directly from folder
    from graph import app_graph

st.set_page_config(page_title="Governance Intelligence Platform", layout="wide")

st.title("🛰️ Multi-Agent Governance Intelligence Platform")
st.markdown("### AD-8 Analysis | NFI-lite Sentiment | CMI-lite Matching")

# Sidebar inputs
st.sidebar.header("Input Configuration")
project_topic = st.sidebar.text_input("Project Topic", "Space Policy Development")
uploaded_file = st.sidebar.file_uploader("Upload Policy Document", type=["txt", "pdf"])

if st.sidebar.button("Run Analysis"):
    if not uploaded_file and not project_topic:
        st.error("Please provide a topic or upload a file.")
    else:
        # Prepare Input
        input_text = ""
        if uploaded_file is not None:
            # Simple text read for now
            try:
                input_text = uploaded_file.read().decode("utf-8")
            except:
                input_text = "Simulated text content from PDF..."
        else:
            input_text = f"Policy document regarding {project_topic} with budget: $100,000 and staff: 10."

        st.info("Initializing Agents...")
        
        # Initial State
        initial_state = {
            "input_text": input_text,
            "project_topic": project_topic,
            "ad8_evidence": [],
            "scout_report": {},
            "features": {},
            "match_score": 0.0
        }

        # Run Graph
        with st.spinner("Agents working..."):
            try:
                result = app_graph.invoke(initial_state)
                
                # Display Results
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("🔍 AD-8 Policy Analysis (Auditor)")
                    if result["ad8_evidence"]:
                        for item in result["ad8_evidence"]:
                            st.write(f"**{item.get('Hook')}**: {item.get('Quote')}")
                    else:
                        st.write("No specific AD-8 evidence found or LLM not configured.")

                    st.subheader("📊 CMI-lite Match Score")
                    score = result["match_score"]
                    st.metric(label="Capability Fit", value=f"{score:.1f}/100")
                    st.json(result["features"])

                with col2:
                    st.subheader("🌍 NFI-lite Narrative Scout")
                    report = result["scout_report"]
                    st.write(f"**Topic**: {report.get('topic')}")
                    st.write(f"**Overall Sentiment**: {report.get('overall_sentiment', 0):.2f}")
                    
                    st.markdown("#### News Sources")
                    for art in report.get("articles", []):
                        st.markdown(f"- [{art.get('title')}]({art.get('url')}) (Pol: {art['sentiment']['polarity']:.2f})")
                        
            except Exception as e:
                st.error(f"Error executing graph: {e}")
                import traceback
                st.code(traceback.format_exc())

st.divider()
st.caption("Powered by LangGraph & Scikit-Learn | System Version 1.0")
