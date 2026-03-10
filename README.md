# GenAI-Powered Marketing Analytics Assistant

An end-to-end analytics product that converts natural language business questions into actionable insights using a **Local LLM** (Ollama) and an **AWS Redshift** Data Warehouse.

## 🚀 Key Features
- **Natural Language to SQL Intent**: Translates messy user queries into structured analytical parameters.
- **Enterprise Data Modeling**: Utilizes a Star Schema in Redshift with Fact (`campaign_performance`) and Dimension (`campaigns`, `channels`) tables.
- **Automated Insights**: Generates executive summaries using a Large Language Model to interpret raw data trends.
- **Interactive Visuals**: Real-time Line and Bar charts using Plotly and Streamlit.

## 🛠️ Tech Stack
- **Data Warehouse:** AWS Redshift (PostgreSQL)
- **AI/LLM:** Ollama (Phi-3 / Llama3)
- **Backend:** Python (Pandas, SQLAlchemy, Psycopg2)
- **Frontend:** Streamlit
- **Visualization:** Plotly

## 📊 Data Model
The system uses a marketing-standard warehouse design:
- `tbl_d_campaigns`: Metadata, budget, and objectives.
- `tbl_d_channels`: Reference for Google, Meta, Email, etc.
- `tbl_f_performance`: Daily grain metrics (Spend, Clicks, Revenue, ROI).

## 📝 How it Works
1. **Parser:** User asks "How did ROI trend yearly?"
2. **LLM:** Extracts `{ "intent": "trend_analysis", "grain": "year" }`.
3. **Analytics:** Python executes an optimized SQL query against Redshift.
4. **Insights:** The LLM reads the resulting dataframe and generates a 2-line business summary.
