import pandas as pd

df = pd.read_csv("st.txt")
df.to_csv("converted_data.csv", index=False)
