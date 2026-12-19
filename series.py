import pandas as pd

scores = pd.Series([88, 92, 75, 64, 95], name="marks")
print(scores)

s_mixed = pd.Series([88, "92", 75])
print(s_mixed)