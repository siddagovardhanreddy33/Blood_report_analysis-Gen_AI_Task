import streamlit as st
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# ----------------------------
# Load Environment Variables
# ----------------------------

load_dotenv()

# Streamlit Cloud → Secrets
# Local Development → .env

api_key = None

try:
    api_key = st.secrets["GOOGLE_API_KEY"]
except Exception:
    api_key = os.getenv("GOOGLE_API_KEY")

# ----------------------------
# Validate API Key
# ----------------------------

if not api_key:
    st.error(
        "GOOGLE_API_KEY not found. Add it to Streamlit Secrets or your .env file."
    )
    st.stop()

# ----------------------------
# Initialize Gemini
# ----------------------------

try:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0,
    )
except Exception as e:
    st.error(f"Failed to initialize Gemini: {e}")
    st.stop()

# ----------------------------
# Streamlit UI
# ----------------------------

st.set_page_config(
    page_title="Blood Work Analysis",
    page_icon="🩸",
    layout="wide"
)

st.title("🩸 Blood Work Analysis Assistant")

uploaded_file = st.file_uploader(
    "Upload Blood Report (.txt)",
    type=["txt"]
)

if uploaded_file:

    blood_report = uploaded_file.read().decode("utf-8")

    st.subheader("Uploaded Blood Report")

    st.text_area(
        label="Blood Report",
        value=blood_report,
        height=300
    )

    if st.button("Analyze Report"):

        extraction_prompt = f"""
You are a medical data extraction assistant.

From the blood report below, extract ALL test values and classify each as:
HIGH, LOW, or NORMAL based on the reference ranges provided.

Format:
| Test Name | Value | Status | Reference Range |

Return only a clean markdown table.

Blood Report:
{blood_report}
"""

        try:
            with st.spinner("Extracting blood values..."):
                extraction_response = llm.invoke(extraction_prompt)
                extracted_values = extraction_response.content

            st.subheader("📊 Blood Work Analysis")
            st.markdown(extracted_values)

            diet_prompt = f"""
You are a clinical nutritionist specializing in Indian dietary habits.

Based on the blood work analysis below:

1. Write a short health summary in 4-5 lines.
2. Create a simple Indian diet plan with ONLY:
   - Foods to Avoid
   - Foods to Eat More Of

Blood Work Analysis:
{extracted_values}
"""

            with st.spinner("Generating health summary and diet plan..."):
                diet_response = llm.invoke(diet_prompt)

            st.subheader("🥗 Health Summary & Diet Plan")
            st.markdown(diet_response.content)

            st.success("Analysis Completed")

        except Exception as e:

            if "RESOURCE_EXHAUSTED" in str(e):
                st.error(
                    "Gemini API quota exceeded. Please try again later or use another API key."
                )

            else:
                st.error(f"Error: {str(e)}")