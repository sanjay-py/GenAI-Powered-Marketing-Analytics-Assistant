import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from analytics.logger_config import get_logger
import streamlit as st

logger = get_logger(__name__)
load_dotenv()

def get_redshift_engine():
    user = os.getenv("REDSHIFT_USER")
    password = os.getenv("REDSHIFT_PASSWORD")
    host = os.getenv("REDSHIFT_HOST")
    port = os.getenv("REDSHIFT_PORT")
    db = os.getenv("REDSHIFT_DATABASE")
    
    # Construct connection string
    url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"
    
    # Create engine with connect_args for better stability
    return create_engine(url)

@st.cache_data(ttl=600)
def run_query(query):
    engine = get_redshift_engine()
    # Use the engine directly which is supported by pandas and handles connection/transaction
    # Workaround for pandas/sqlalchemy compatibility issue: manually execute and create DF
    with engine.connect() as conn:
        logger.info(f"Executing SQL: {query}")
        result = conn.execute(text(query))
        df = pd.DataFrame(result.fetchall(), columns=result.keys())
        logger.info(f"Query successful. Rows returned: {len(df)}")  
    return df