import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("googleplaystore.csv")
df = df[df["Price"''] != "Everyone"]

df["Rating"] = df["Rating"].fillna(df["Rating"].mean())
df["Size"] = df["Size"].replace("Varies with device", "-1")

def convert_size(size_str):
    if str(size_str) == "-1":
        return -1.0

    if "M" in str(size_str):
        return float(str(size_str).replace("M", ""))
    if "k" in str(size_str):
        return float(str(size_str).replace("k", "")) / 1024

    return float(size_str)


df["Size"] = df["Size"].apply(convert_size)

df["Installs"] = (
    df["Installs"].str.replace("+","", regex=False).str.replace(",", "", regex=False)
)
df["Installs"] = df["Installs"].astype(int)

df["Type"] = df["Type"].fillna("Free")

df["Price"] = df["Price"].str.replace("$", "", regex=False)
df["Price"] = df["Price"].astype(float)

print(df.info())
print(df.head())

plt.figure(figsize=(10, 6))
sns.histplot(df["Rating"], bins=30, kde=True, color="skyblue")
plt.title("Rating apps")
plt.xlabel("Rating")
plt.ylabel("Quantity")
plt.show()