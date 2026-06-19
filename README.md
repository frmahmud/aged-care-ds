# Aged Care Demand Forecasting 🇦🇺

> **End-to-end data science project — Australian Public Sector**
> Forecasting aged care demand risk across SA2 regions using ABS demographic projections and AIHW open data.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Data](https://img.shields.io/badge/Data-Open%20Government-orange)

---

## Project Overview

Australia's population is ageing rapidly. The AIHW projects that the number of
Australians aged 65+ will **double by 2058**, putting major pressure on aged
care infrastructure, workforce, and funding. This project asks: **which
communities will face the highest aged care demand risk over the next decade,
and where are the biggest service gaps today?**

Using entirely free, publicly available data from ABS and AIHW, this project
delivers three analytical outputs:

| Task | Technique | Result |
|------|-----------|--------|
| Demand risk classification | XGBoost + SHAP | SA2-level risk map (High/Medium/Low) |
| Recipient demand forecasting | Prophet | 10-year quarterly forecast per region |
| Policy text analysis | LDA + VADER sentiment | 6 topics tracked 2018–2024 |

---

## Key Finding

High aged-care demand risk is concentrated in:

- **Remote and Very Remote regions** — fastest-growing 65+ populations combined with the lowest residential bed and Home Care Package supply
- **Outer regional centres** — moderate growth but persistent service gaps
- **Low IRSD decile regions** — socio-economic disadvantage compounds service access barriers

SHAP analysis confirmed that **projected 65+ population growth** and **service
gap score** are the strongest predictors of demand risk, with **IRSD score**
and **remoteness category** as important secondary drivers.

---

## Repository Structure

```
aged-care-ds/
│
├── notebooks/
│   ├── 01_problem_framing.ipynb        # Problem statement, data strategy, ethics
│   ├── 02_data_collection.ipynb        # ABS/AIHW data ingestion pipelines
│   ├── 03_eda.ipynb                    # Exploratory data analysis
│   ├── 04_feature_engineering.ipynb    # Feature engineering + preprocessing
│   ├── 05_modelling.ipynb              # XGBoost classification + Prophet forecasting
│   ├── 06_nlp_policy_analysis.ipynb    # LDA topic model + VADER sentiment
│   └── 07_executive_report.ipynb       # Reporting, model card, dashboard
│
├── data/
│   ├── raw/          # Source files (not tracked in Git)
│   └── processed/    # Cleaned, feature-engineered outputs (not tracked in Git)
│
├── models/           # Serialised model files (not tracked in Git)
├── app/
│   └── dashboard.py  # Plotly Dash interactive dashboard
├── reports/          # Charts and HTML exports
├── MODEL_CARD.md     # Model documentation and limitations
├── requirements.txt  # Python dependencies
└── README.md
```

---

## Setup & Run

### Prerequisites

- Python 3.11+
- Windows / macOS / Linux
- ~1 GB disk space for datasets

### Installation

```bash
# Clone the repository
git clone https://github.com/frmahmud/aged-care-ds.git
cd aged-care-ds

# Create virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### Run notebooks in order

Open each notebook in `notebooks/` and run **Run → Run All Cells**:

```
01 → 02 → 03 → 04 → 05 → 06 → 07
```

### Launch the dashboard

```bash
python app/dashboard.py
# Open http://127.0.0.1:8050
```

---

## Data Sources

All data is open, publicly available, and licensed under CC BY 4.0:

| Dataset | Source | URL |
|---------|--------|-----|
| ABS SEIFA 2021 (IRSD, IRSAD) | Australian Bureau of Statistics | [abs.gov.au](https://abs.gov.au) |
| ABS Regional Population by Age | Australian Bureau of Statistics | [abs.gov.au](https://abs.gov.au) |
| ABS Remoteness Structure (ASGS 2021) | Australian Bureau of Statistics | [abs.gov.au](https://abs.gov.au) |
| AIHW Aged Care Data (GEN) | AIHW | [gen-agedcaredata.gov.au](https://gen-agedcaredata.gov.au) |
| Royal Commission Final Report | Royal Commission into Aged Care Quality and Safety | [agedcare.royalcommission.gov.au](https://agedcare.royalcommission.gov.au) |
| DSS Aged Care Annual Reports | Department of Social Services | [dss.gov.au](https://dss.gov.au) |

---

## Ethics & Limitations

This project uses only **aggregated, non-personal data** at SA2 region level.
No individual-level data was accessed or used. Demand risk scores are intended
for **regional infrastructure and workforce planning** only — not for
individual care eligibility assessments or provider performance benchmarking.

See [MODEL_CARD.md](MODEL_CARD.md) for full documentation of model
limitations, ethical considerations, and recommendations for responsible use.

---

## Author

**Firoz Mahmud**
fmahmud.ruet@gmail.com
Data Analyst
Department of Social Services

---

## Licence

MIT Licence — see [LICENSE](LICENSE) for details.
Data sources: CC BY 4.0 (Australian Government Open Data)
