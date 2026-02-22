🚀 Executive Insight ETL Pipeline

An end-to-end Data Engineering project that transforms fragmented warehouse data into actionable business intelligence.

## 🛠️ Tech Stack

- **Language:** Python 3.13 (Pandas, SQLAlchemy, Plotly)
- **Database:** MySQL 8.0 (Homebrew managed)
- **Visualization:** Streamlit
- **Environment:** macOS (Apple Silicon)

## 💡 Economic Logic Applied

- **Currency Normalization:** Automated conversion of USD sales to CAD.
- **Data Integrity:** Handled null values in units_sold and standardized ISO date formats.
- **Scalability:** Migrated flat-file storage to a relational database.

## 🚀 How to Run

1. Clone the repo.
2. Activate venv: `source venv/bin/activate`
3. Run the pipeline: `python main.py`
4. Launch dashboard: `streamlit run src/dashboard.py`
<img width="1324" height="1184" alt="dashboard_preview" src="https://github.com/user-attachments/assets/b57da0b5-4bc2-4ef4-b65b-d558217ea436" />
