import pandas as pd

df = pd.read_csv("student_performance_dataset.csv")

print(df.head())

print("\nInformation\n")

print(df.info())

print("\nMissing Values\n")

print(df.isnull().sum())