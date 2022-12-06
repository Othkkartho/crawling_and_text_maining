import psycopg2
import pandas as pd

db = psycopg2.connect(host='localhost', dbname='aitestdb', user='aiuser', password='user', port=5432)
cursor = db.cursor()
query = "select * from writing"
df = pd.read_sql(query, db)

contexts = df['contexts']

for context in contexts:
    break
