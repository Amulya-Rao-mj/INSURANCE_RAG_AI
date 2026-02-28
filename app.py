import streamlit as st
import json
from langchain_groq import ChatGroq

from config import GROQ_API_KEY, MODEL_NAME
from rag.chunker import chunk_policy
from rag.vector_store import create_vector_store
from rag.retriever import retrieve_clauses
from engine.prompt import build_prompt
from engine.decision_loop import decision_loop
from engine.risk_engine import calculate_risk_score
from utils.sheets_logger import log_to_sheets

st.set_page_config(page_title="Insurance Risk Analyzer", page_icon="🧠")

st.title("🧠 Insurance Claim Risk Analyzer")
st.markdown("Clause-Grounded Risk Detection using RAG + Groq")

policy_text = st.text_area("📄 Paste Insurance Policy Text")
claim_text = st.text_area("🧾 Enter Claim Scenario")

if st.button("Analyze Claim"):

    # ✅ Input validation
    if not policy_text.strip() or not claim_text.strip():
        st.error("⚠ Please provide both Policy Text and Claim Scenario.")
        st.stop()

    try:
        with st.spinner("Analyzing claim..."):

            # 1️⃣ Chunk policy
            chunks = chunk_policy(policy_text)

            # 2️⃣ Create vector store
            vectorstore = create_vector_store(chunks)

            # 3️⃣ Retrieve relevant clauses
            clauses = retrieve_clauses(vectorstore, claim_text)
            context = "\n".join(clauses)

            # 4️⃣ Initialize Groq LLM
            llm = ChatGroq(
                groq_api_key=GROQ_API_KEY,
                model_name=MODEL_NAME,
                temperature=0
            )

            # 5️⃣ Build prompt
            prompt = build_prompt(context, claim_text)

            # 6️⃣ Decision loop
            result = decision_loop(llm, prompt)

            # 7️⃣ Risk scoring
            score, level = calculate_risk_score(result)
            result["risk_score"] = score
            result["risk_level"] = level

        # ✅ Display output
        st.success("✅ Analysis Complete")
        st.json(result)

        # 8️⃣ Log to Google Sheets (safe)
        try:
            log_to_sheets(result)
            st.info("📊 Logged to Google Sheets successfully.")
        except Exception as sheet_error:
            st.warning("⚠ Could not log to Google Sheets.")
            st.write(sheet_error)

    except Exception as e:
        st.error("❌ Something went wrong during analysis.")
        st.write(e)