import pandas as pd

df = pd.DataFrame({
    "roll_no": ["S-101", "S-102", "S-103", "S-104"],
    "name": ["Ali", "Ayesha", "Bilal", "Fatima"],
    "class_name": ["10-A", "10-A", "10-B", "10-A"],
    "marks": [88, 92, 75, 95],
})

# Students with marks >= 85
high_scorers = df[df["marks"] >= 85]
print(high_scorers)

# Multiple conditions
filtered = df[(df["class_name"] == "10-A") & (df["marks"] > 90)]
print(filtered)