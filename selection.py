import pandas as pd

df = pd.DataFrame({
    "roll_no": ["S-101", "S-102", "S-103", "S-104"],
    "name": ["Ali", "Ayesha", "Bilal", "Fatima"],
    "marks": [88, 92, 75, 95],
})

# Single column (returns a Series)
print(df["name"])

# Multiple columns (returns a DataFrame)
print(df[["name", "marks"]])

# Row selection by index position
print(df.iloc[0])          # first row
print(df.iloc[0:2, 0:2])    # rows 0-1, cols 0-1

# Row selection by label/condition
print(df.loc[df["roll_no"] == "S-102", ["name", "marks"]])