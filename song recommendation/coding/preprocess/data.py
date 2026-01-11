import pandas as pd 

df = pd.read_csv("newsongs.csv")

#df["track"] = df["track"].str.strip()

df["artist"] = df["artist"].str.strip()


df.to_csv("newersongs.csv", index=False)