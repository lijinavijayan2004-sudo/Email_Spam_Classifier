import streamlit as st
import time
from datetime import datetime
import pandas as pd

from utils.predictor import predict_email
from utils.charts import (
    create_probability_chart,
    create_confidence_gauge
)

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Smart Email Spam Detector",
    page_icon="📧",
    layout="wide"
)

# ---------------------------------------------------
# LOAD CSS
# ---------------------------------------------------

try:
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except:
    pass

# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------------------------------------------
# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/security-checked.png",
        width=70
    )

    st.title("📧 Smart Spam Detector")

    st.markdown("""
    <div style="
    background:linear-gradient(135deg,#2563eb,#1d4ed8);
    padding:15px;
    border-radius:12px;
    color:white;
    text-align:center;
    margin-bottom:15px;
    ">
    <h3>Machine Learning Dashboard</h3>
    <p>Spam Detection System</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption("Machine Learning Dashboard")

    st.divider()

    st.markdown("### 📊 Model Information")

    st.metric("Algorithm", "Naive Bayes")

    st.metric("Vectorizer", "CountVectorizer")

    st.metric("Version", "v1.0")

    st.metric("Status", "🟢 Ready")

    st.divider()

    st.markdown("### 🚀 Features")

    st.markdown("""
    - Spam Detection
    - Confidence Score
    - Probability Graph
    - Prediction History
    - Interactive Dashboard
    """)

    st.divider()

    st.caption("Developed by")
    st.write("**LIJINAVIJAYAN**")
# ---------------------------------------------------


# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

st.markdown("""
<div class="hero">

<h1>📧 Smart Email Spam Detector</h1>

<p>
Detect spam emails instantly using Machine Learning
</p>

</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# TOP METRICS
# ---------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🤖 Model", "Naive Bayes")

with col2:
    st.metric("📚 Dataset", "5572 Emails")

with col3:
    st.metric("🎯 Accuracy", "98.7%")

with col4:
    st.metric("🟢 Status", "Ready")

st.divider()

# ---------------------------------------------------
# MAIN LAYOUT
# ---------------------------------------------------

left, right = st.columns([1.7,1])

# ===================================================
# LEFT
# ===================================================

with left:

    st.subheader("📨 Email Input")

    message = st.text_area(
    "Paste your Email or SMS",
    value=st.session_state.get("sample", ""),
    height=320,
    placeholder="Paste your email content here..."
   )
    # ---------------------------------------------------
# ---------------------------------------------------
# EMAIL ANALYTICS
# ---------------------------------------------------

    if message.strip():

        words = len(message.split())

        characters = len(message)

        sentences = len([
        s for s in message.replace("!", ".").replace("?", ".").split(".")
        if s.strip()
             ])

        reading_time = max(1, round(words / 200 * 60))

        st.markdown("### 📈 Email Statistics")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("📝 Words", words)
        c2.metric("🔠 Characters", characters)
        c3.metric("📄 Sentences", sentences)
        c4.metric("⏱️ Read Time", f"{reading_time} sec")

# ---------------------------------------------------
# QUICK TEST
# ---------------------------------------------------

    st.markdown("### 🧪 Quick Test")

    ex1, ex2 = st.columns(2)

    if ex1.button("📧 Spam Example"):
         st.session_state.sample = """Congratulations!

         You have won ₹25,00,000.

         Click below immediately to claim.

         http://claim-now.xyz"""

    if ex2.button("📨 Ham Example"):
        st.session_state.sample = """Hi Lijina,

        Tomorrow's project review starts at 10 AM.

        Please bring your presentation.

        Thank you."""
        st.rerun()

# ---------------------------------------------------
# BUTTONS
# ---------------------------------------------------

    c1, c2 = st.columns(2)

    analyze = c1.button(
    "🔍 Analyze",
    use_container_width=True
  )

    clear = c2.button(
     "🗑 Clear",
     use_container_width=True
  )
    if clear:
     st.session_state.sample = ""
     st.rerun()

     st.markdown("### 📋 Email Analysis Summary")

    if message.strip():

        st.info(f"""
        **Email Length:** {characters} characters

        **Total Words:** {words}

        **Estimated Read Time:** {reading_time} seconds

        **Status:** Ready for Analysis
        """)

    else:
        st.info("Enter an email to view its analysis summary.")
    
# ===================================================
# RIGHT
# ===================================================

with right:

    st.subheader("📊 Prediction Dashboard")

    if analyze:

        if message.strip() == "":
            st.warning("⚠️ Please enter an email.")

        else:

             with st.spinner("🔍 Analyzing email..."):
              time.sleep(1)
              result, confidence, spam_prob, ham_prob = predict_email(message)            
            
             if result == "Spam":

                st.markdown("""
                <div style="
                background:linear-gradient(135deg,#ef4444,#dc2626);
                padding:30px;
                border-radius:20px;
                color:white;
                text-align:center;
                box-shadow:0 12px 25px rgba(239,68,68,.35);
                ">

                <h1>🚨 SPAM DETECTED</h1>

                <p style="font-size:22px;font-weight:bold ;color:white;">
                Risk Level: HIGH
                </p>

                </div>
                """, unsafe_allow_html=True)

             else:

                st.markdown("""
                <div style="
                background:#16a34a;
                padding:25px;
                border-radius:15px;     
                text-align:center;
                color:white;
                ">

                <h2 style="color:white;">
                    ✅ SAFE EMAIL
                </h2>

                <h4 style="color:white;font-size:22px;font-weight:bold;">
                Risk Level : LOW
                </h4>

                </div>
                        """, unsafe_allow_html=True)
             st.metric(
                "Model Confidence",
                f"{confidence:.2f}%"
            )
             st.progress(confidence/100)

             st.plotly_chart(
                create_confidence_gauge(confidence),
                use_container_width=True
             )

             st.plotly_chart(
                create_probability_chart(
                    spam_prob,
                    ham_prob
                ),
                use_container_width=True
            )
             record = {
                 "Time": datetime.now().strftime("%H:%M:%S"),
                 "Prediction": result,
                 "Confidence": f"{confidence:.2f}%"
                  }

             if not st.session_state.history or st.session_state.history[-1] != record:
                     st.session_state.history.append(record)

             else:
                        st.info(
                        "Your prediction results will appear here after clicking **Analyze**."
                         )

# ---------------------------------------------------
# HISTORY
# ---------------------------------------------------

st.divider()

st.subheader("📜 Prediction History")

if len(st.session_state.history)==0:

    st.info("No predictions yet.")

else:

    history_df = pd.DataFrame(st.session_state.history)

    st.dataframe(
    history_df,
    use_container_width=True,
    hide_index=True
    )

    st.download_button(
    "📥 Download History",
    history_df.to_csv(index=False),
    "prediction_history.csv",
    "text/csv"
  )

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.divider()

st.markdown("""
<div style="
text-align:center;
padding:20px;
color:#6b7280;
">

### 📧 Smart Email Spam Detector

Built with ❤️ using

🐍 Python • 🤖 Scikit-learn • 📊 Plotly • 🚀 Streamlit

**Developed by LIJINAVIJAYAN**

</div>
""", unsafe_allow_html=True)