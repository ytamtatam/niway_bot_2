
import pandas as pd

def load_tnved(file_path):
    return pd.read_excel(file_path)

def search_tnved(df, query):
    query = query.lower()
    res = df[df.iloc[:,1].astype(str).str.lower().str.contains(query, na=False)]
    return res.head(3)
