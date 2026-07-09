import pandas as pd
import sqlite3

def get_failed_payments_by_gateway():
    conn = sqlite3.connect("smartops.db")
    failed_payments = conn.execute("SELECT * FROM payments WHERE payment_status = 'FAILED'")
    rows = failed_payments.fetchall()
    conn.close()
    return rows