import pandas as pd
import matplotlib.pyplot as plt

print("Python works!")

df = pd.DataFrame({
    "sales": [100, 120, 130],
    "customers": [30, 45, 50]
})

print(df.describe())