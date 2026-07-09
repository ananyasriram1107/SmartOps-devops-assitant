import pandas as pd
import duckdb

def get_api_error_logs():
    conn = duckdb.connect("smartops.duckdb")
    api_error_logs = conn.execute("SELECT * FROM logs WHERE level = 'ERROR'").fetchdf()
    conn.close()
    return api_error_logs.to_dict(orient="records")

def get_slow_api_requests(threshold_ms=1000):
    conn = duckdb.connect("smartops.duckdb")
    slow_requests = conn.execute(f"SELECT * FROM logs WHERE response_time_ms > {threshold_ms}").fetchdf()
    conn.close()
    return slow_requests.to_dict(orient="records")