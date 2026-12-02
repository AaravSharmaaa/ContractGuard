import streamlit as st
from transformers import pipeline
from PIL import Image
import os

# 1. Page & Branding Setup
st.set_page_config(page_title="ContractGuard: AI Legal Protection", page_icon="⚖️", layout="wide")

# Custom CSS for the "Legal Tech" look
st.markdown("""
    <style>
    div.stButton > button:first-child {
        background-color: #007bff; color: white; border-radius: 5px; height: 3.5em; width: 100%;
        font-weight: bold; font-size: 1.1em;
    }
    .stTextArea textarea { border: 1px solid #3e4250; }
    </style>
    """, unsafe_allow_html=True)

# 2. Sidebar with Logo and Aarav's Name
with st.sidebar:
    logo_path = os.path.join("branding", "logo.png")
    if os.path.exists(logo_path):
        # FIXED: Changed use_column_width to use_container_width
        st.image(logo_path, use_container_width=True)
    else:
        st.subheader("⚖️ ContractGuard")
    
    st.markdown("---")
    st.write("👤 **Developed by:** Aarav Sharma")
    st.write("✅ **System Status:** Online")
    st.write("🌐 **Engine:** Neural Forensic v1.0")

# 3. Main Interface Header
st.title("⚖️ ContractGuard: AI Legal Protection")
st.markdown("##### Detect hidden predatory risks in freelance contracts using neural inference.")
st.divider()

# 4. Load AI Engine
@st.cache_resource
def load_ai_engine():
    return pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

with st.spinner("AI Engine is warming up..."):
    classifier = load_ai_engine()

# 5. The Audit Section
st.markdown("### 📝 Paste Clause for AI Audit")
user_input = st.text_area("", placeholder="Paste the specific paragraph from your contract here...", height=200)

# The Big CTA Button
if st.button("Audit Contract with AI Protection"):
    if user_input.strip():
        risk_categories = ["Standard Fair Clause", "Unfair Payment Terms", "Intellectual Property Theft", "Liability Trap"]
        
        with st.spinner("Executing Forensic Audit..."):
            result = classifier(user_input, candidate_labels=risk_categories)
            top_risk = result['labels'][0]
            score = result['scores'][0]

        # 6. Results Display
        st.markdown("---")
        st.markdown("### 🔍 Forensic Findings")
        
        c1, c2 = st.columns(2)
        c1.metric("Primary Classification", top_risk)
        c2.metric("AI Confidence Level", f"{score:.1%}")

        if top_risk == "Standard Fair Clause" and score > 0.60:
            st.success(f"✅ **VERDICT: SAFE.** This clause appears fair and follows industry standards.")
        else:
            st.error(f"🚨 **VERDICT: CRITICAL ALERT.** Potential {top_risk.upper()} detected.")
            st.warning("💡 **Legal Tip:** Request a revision. This clause may negatively affect your rights or payments.")
    else:
        st.warning("Please paste a clause to begin the analysis.")