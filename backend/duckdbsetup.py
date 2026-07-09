import duckdb 
import pandas as pd

conn = duckdb.connect("smartops.duckdb")

#logs
df1 = pd.read_csv("data/logs.csv")
df1.to_sql("logs", conn, if_exists="replace", index=False)

#deployments
df2 = pd.read_csv("data/deployments.csv")    
df2.to_sql("deployments", conn, if_exists="replace", index=False)