import pandas as pd

df = pd.read_csv("data_insertion/food_category_100k.csv")
print(df["food_category"].value_counts())


print("Rows:", df.shape[0])
print("Unique food_category:", df["food_category"].nunique())
print(df["food_category"].value_counts())

print(pd.crosstab(df["next_task"], df["food_category"]))


