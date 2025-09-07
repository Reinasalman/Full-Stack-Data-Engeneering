import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("https://people.sc.fsu.edu/~jburkardt/data/csv/hw_200.csv")
engine = create_engine('postgresql://postgres:Reinasalman123@localhost:5432/etl_course')
df.to_sql("students_data", engine, schema="raw_data", if_exists="replace", index=False)

