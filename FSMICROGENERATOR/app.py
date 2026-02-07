import streamlit as st
import os
from generators.backend_generator import generate_backend
from generators.frontend_generator import generate_frontend
from generators.database_generator import generate_database

st.title("FSMICROGENERATOR")
st.subheader("Microservices Driven Automation in Full Stack Development")

st.sidebar.header("Configuration")

service_name = st.sidebar.text_input("Service Name", "MyService")
backend_lang = st.sidebar.selectbox("Backend Language", ["Node.js", "Python", "Java"])
frontend_framework = st.sidebar.selectbox("Frontend Framework", ["React", "Vue", "Angular"])
database = st.sidebar.selectbox("Database", ["MongoDB", "PostgreSQL", "MySQL"])
endpoints = st.sidebar.text_area("API Endpoints (one per line)", "GET /api/users\nPOST /api/users")

if st.button("Generate Microservice"):
    with st.spinner("Generating..."):
        # Generate backend
        backend_code = generate_backend(service_name, backend_lang, endpoints, database)
        st.code(backend_code, language="javascript" if backend_lang == "Node.js" else "python")

        # Generate frontend
        frontend_code = generate_frontend(service_name, frontend_framework, endpoints)
        st.code(frontend_code, language="javascript")

        # Generate database schema
        db_schema = generate_database(database, endpoints)
        st.code(db_schema, language="sql")

    st.success("Generation complete!")

st.markdown("---")
st.markdown("Bridging Efficiency and Innovation with FSMICROGENERATOR")
