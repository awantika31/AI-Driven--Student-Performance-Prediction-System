import pandas as pd
import random

data = []

genders = ["Male", "Female"]
parents = ["High School", "Bachelor", "Master"]
lunch = ["Standard", "Free/Reduced"]
prep = ["Completed", "None"]
performance = ["Fail", "Pass", "Excellent"]

for i in range(500):

    gender = random.choice(genders)

    math = random.randint(30,100)
    reading = random.randint(30,100)
    writing = random.randint(30,100)

    attendance = random.randint(50,100)

    study = random.randint(1,8)

    parent = random.choice(parents)

    lunch_type = random.choice(lunch)

    test = random.choice(prep)

    avg = (math + reading + writing) / 3

    if avg >= 85:
        perf = "Excellent"
    elif avg >= 60:
        perf = "Pass"
    else:
        perf = "Fail"

    data.append([
        gender,
        math,
        reading,
        writing,
        attendance,
        study,
        parent,
        lunch_type,
        test,
        perf
    ])

df = pd.DataFrame(data, columns=[
    "Gender",
    "Math",
    "Reading",
    "Writing",
    "Attendance",
    "Study_Hours",
    "Parental_Education",
    "Lunch",
    "Test_Preparation",
    "Performance"
])

df.to_csv("student_performance.csv", index=False)

print("student_performance.csv created successfully!")