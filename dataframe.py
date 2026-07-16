import pandas as pd

# Create a DataFrame with 5 students
df = pd.DataFrame({
    "Name": ["Aryan", "Rahul", "Priya", "Neha", "Aman"],
    "Marks": [85, 78, 92, 88, 75],
    "Age": [17, 18, 17, 18, 17]
})

print("Original DataFrame:")
print(df)

# Add a new City column
df["City"] = ["Delhi", "Mumbai", "Lucknow", "Kanpur", "Agra"]

print("\nAfter Adding City Column:")
print(df)

# Add one new student
new_student = pd.DataFrame({
    "Name": ["Riya"],
    "Marks": [90],
    "Age": [18],
    "City": ["Jaipur"]
})

df = pd.concat([df, new_student], ignore_index=True)

print("\nAfter Adding New Student:")
print(df)

# Update one student's marks (Rahul's marks)
df.loc[df["Name"] == "Rahul", "Marks"] = 82

print("\nAfter Updating Rahul's Marks:")
print(df)

# Delete one student (Aman)
df = df[df["Name"] != "Aman"]

print("\nAfter Deleting Aman:")
print(df)

# Reset the index
df = df.reset_index(drop=True)

print("\nAfter Resetting Index:")
print(df)

# Rename Marks to Score
df = df.rename(columns={"Marks": "Score"})

print("\nFinal DataFrame:")
print(df)