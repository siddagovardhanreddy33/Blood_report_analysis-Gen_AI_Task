# Blood_report_analysis-Gen_AI_Task


# Blood Report Analysis

Blood Report Analysis is a simple AI-powered project that analyzes blood test reports using Google Gemini and LangChain.

The application extracts blood test values, compares them against reference ranges, identifies abnormal results, and generates health insights along with dietary recommendations.

## Features

* Analyze blood test reports
* Detect HIGH, LOW, and NORMAL values
* Generate health summaries
* Create personalized diet recommendations
* Support multiple blood report samples
* Streamlit-based user interface

## Tech Stack

* Python
* LangChain
* Google Gemini
* Streamlit
* UV

## Repository Structure

```text
BLOOD_REPORT_ANALYSIS/
│
├── analysis/
│   ├── app.py
│   ├── blood_report_analysis.ipynb
│   └── blood_work.txt
│
├── Blood_Reports/
│   ├── Govardhan_Blood_report.txt
│   ├── Raghu_Blood_report.txt
│   ├── Shiva_Blood_report.txt
│   ├── Tobi_Blood_report.txt
│   └── Vasu_Blood_report.txt
│
├── .env
├── .gitignore
├── .python-version
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd BLOOD_REPORT_ANALYSIS
```

Install dependencies:

```bash
uv sync
```

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

## Running the Project

Run the main application:

```bash
uv run python main.py
```

Run the Streamlit application:

```bash
uv run streamlit run analysis/app.py
```

Open the Jupyter notebook:

```bash
uv run jupyter notebook analysis/blood_report_analysis.ipynb
```

## Sample Data

Sample blood reports are available in:

```text
Blood_Reports/
```

These files can be used to test the blood report extraction and recommendation workflow.

## Disclaimer

This project is intended for educational and demonstration purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment.
