import sqlite3
import json
import pandas as pd


conn = sqlite3.connect("smartops.db")

#payments
df1 = pd.read_csv("data/pay.csv")
df1.to_sql("payments", conn, if_exists="replace", index=False)

#users
df2 = pd.read_csv("data/users.csv")
df2.to_sql("users", conn, if_exists="replace", index=False)

conn.commit()
conn.close()