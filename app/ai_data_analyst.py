import sys
import os

# Add project root directory to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st # type: ignore
import pandas as pd # type: ignore  # noqa: F401

from utils.file_processing import load_file
from utils.visualization import create_chart
from agents.duckdb_agent import DuckDBAgent

st.title("AI Data Analysis Agent")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel dataset",
    type=["csv", "xlsx"]
)

if uploaded_file:
    
    df = load_file(uploaded_file)
    
    st.subheader("Dataset Preview")
    st.dataframe(df)
    
    agent = DuckDBAgent()
    
    agent.load_dataframe(df)
    
    question = st.text_input("Ask a question about the dataset:")
    
    if question:
        
        sql = agent.generate_sql(question)
        
        st.subheader("Generated SQL")
        st.code(sql)
        
        result = agent.run_query(sql)
        
        st.subheader("Query Result")
        st.dataframe(result)
        
        fig = create_chart(result)
        
        if fig:
            st.pyplot(fig)