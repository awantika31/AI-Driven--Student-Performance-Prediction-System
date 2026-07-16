import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student_performance_dataset.csv")

print(df.head())

# Performance Distribution
plt.figure(figsize=(8,5))
sns.countplot(x="Performance_Category",data=df)
plt.title("Performance Category Distribution")
plt.show()

# Attendance vs Final Score
plt.figure(figsize=(8,5))
sns.scatterplot(x="Attendance",y="Final_Score",data=df)
plt.title("Attendance vs Final Score")
plt.show()

# Study Hours vs Final Score
plt.figure(figsize=(8,5))
sns.scatterplot(x="Study_Hours_Per_Week",y="Final_Score",data=df)
plt.title("Study Hours vs Final Score")
plt.show()

# Heatmap
numeric=df.select_dtypes(include=["int64","float64"])

plt.figure(figsize=(10,8))
sns.heatmap(numeric.corr(),annot=True,cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("Analysis Completed")