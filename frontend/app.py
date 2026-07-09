import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="SmartOps", layout="wide")

st.title("SmartOps")

st.write("Ask an operational question in natural language.")

query = st.text_input(
    "Query",
    placeholder="e.g. Show failed payments by gateway"
)

submit = st.button("Run Query")

if submit and query:
    with st.spinner("Thinking..."):
        try:
            response = requests.post(
                f"{BACKEND_URL}/query",
                json={"query": query},
            )

            response.raise_for_status()

            payload = response.json()

            st.subheader("Query Results")

            st.write("**Selected Function:**", payload["function"])
            st.write("**Arguments:**", payload["arguments"])

            results = payload.get("results", [])

            if results:
                st.table(results)
            else:
                st.info("No results returned.")

            st.subheader("Explanation")
            st.write(payload["explanation"])

        except requests.RequestException as exc:
            st.error(f"Backend request failed:\n{exc}")