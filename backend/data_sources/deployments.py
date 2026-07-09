import pandas as pd
import sqlite3
import duckdb

def get_failed_deployments():
    
    conn = duckdb.connect("smartops.duckdb")
    failed_deployments = conn.execute("SELECT * FROM deployments WHERE status = 'FAILED'").fetchdf()
    conn.close()
    return failed_deployments.to_dict(orient="records")

def get_deployment_history():
    conn = duckdb.connect("smartops.duckdb")
    deployment_history = conn.execute("SELECT * FROM deployments").fetchdf()
    conn.close()
    return deployment_history.to_dict(orient="records")

def get_recent_deployments(limit=10):
    conn = duckdb.connect("smartops.duckdb")
    recent_deployments = conn.execute(f"SELECT * FROM deployments ORDER BY timestamp DESC LIMIT {limit}").fetchdf()
    conn.close()
    return recent_deployments.to_dict(orient="records")