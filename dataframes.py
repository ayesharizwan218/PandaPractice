import pandas as pd
data = {
    "roll_no": ["S-101", "S-102", "S-103", "S-104", "S-105"],
    "name": ["Ali", "Ayesha", "Bilal", "Fatima", "Hamza"],
    "class_name": ["10-A", "10-A", "10-B", "10-B", "10-A"],
    "marks": [88, 92, 75, None, 95],
}

df = pd.DataFrame(data)
print(df)

