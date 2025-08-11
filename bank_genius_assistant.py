import streamlit as st
import requests

# Set up the Streamlit page
st.set_page_config(page_title="🏦 Bank Genius Assistant", layout="wide")

# UI Header
st.markdown("""
    <div style='text-align: center; padding: 20px 0;'>
        <h1 style='color:#2C3E50;'>🏦 Bank Genius Assistant</h1>
        <p style='font-size:18px; color:gray;'>Your personal AI banker for financial queries</p>
    </div>
""", unsafe_allow_html=True)

# Input form
with st.form("query_form"):
    user_input = st.text_area("💬 Ask your banking or finance-related question below:", height=100, placeholder="e.g., What is a fixed deposit?")
    submitted = st.form_submit_button("Ask")

# Hugging Face Inference API setup
api_url = "https://api-inference.huggingface.co/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B"
headers = {
    "Authorization": f"Bearer {st.secrets['api']['hf_token']}"
}

# Process the input only after form submission
if submitted:
    if user_input.strip():
        with st.spinner("Thinking..."):
            try:
                payload = {
                    "inputs": f"Q: {user_input}\nA:",
                    "parameters": {"max_new_tokens": 300}
                }
                response = requests.post(api_url, headers=headers, json=payload)

                if response.status_code == 200:
                    result = response.json()
                    if isinstance(result, dict) and "generated_text" in result:
                        full_response = result["generated_text"]
                    elif isinstance(result, list) and "generated_text" in result[0]:
                        full_response = result[0]["generated_text"]
                    else:
                        full_response = "🤖 Couldn't parse model response."

                    # Extract only the answer part
                    answer = full_response.split("A:")[-1].strip()

                    st.success("✅ Here's what I found:")
                    st.markdown(f"**💡 Answer:** {answer}")
                else:
                    st.error(f"❌ API Error: {response.status_code}")
                    st.text(response.text)
            except Exception as e:
                st.error(f"🚨 Error: {str(e)}")
    else:
        st.warning("⚠️ Please enter a valid question.")
