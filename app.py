import streamlit as st
import pandas as pd
import pickle
import plotly.express as px

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# ----------------------------
# Load Model
# ----------------------------
model = pickle.load(open("model.pkl", "rb"))
label_encoders = pickle.load(open("label_encoders.pkl", "rb"))

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("student_performance.csv")

st.title("🎓 AI Student Performance Prediction System")
st.markdown("---")

menu = st.sidebar.selectbox(
    "Select Menu",
    [
        "Home",
        "Dataset",
        "Visualizations",
        "Prediction",
        "AI Chatbot",
        "About"
    ]
)

# ==========================================
# HOME
# ==========================================

if menu == "Home":

    st.header("Welcome")

    st.write("""
This AI application predicts student performance using Machine Learning.

### Features
- Student Performance Prediction
- Data Visualization
- Accuracy using Random Forest
- Interactive Dashboard
""")

    col1, col2, col3 = st.columns(3)

    col1.metric("Students", len(df))
    col2.metric("Features", len(df.columns))
    col3.metric("Model", "Random Forest")
  # ==========================================
# DATASET
# ==========================================

elif menu == "Dataset":

    st.header("Dataset")

    st.dataframe(df)

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Statistics")
    st.write(df.describe())

    st.subheader("Missing Values")
    st.write(df.isnull().sum())
      # ==========================================
# VISUALIZATION
# ==========================================

elif menu == "Visualizations":

    st.header("Data Visualizations")

    fig1 = px.histogram(
        df,
        x="Math",
        title="Math Score Distribution"
    )

    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.scatter(
        df,
        x="Reading",
        y="Writing",
        color="Performance",
        title="Reading vs Writing"
    )

    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.box(
        df,
        x="Gender",
        y="Math",
        color="Gender",
        title="Math Score by Gender"
    )

    st.plotly_chart(fig3, use_container_width=True)

    fig4 = px.pie(
        df,
        names="Performance",
        title="Performance Distribution"
    )

    st.plotly_chart(fig4, use_container_width=True)
    # ==========================================
# PREDICTION
# ==========================================

elif menu == "Prediction":

    st.header("Predict Student Performance")

    gender = st.selectbox(
        "Gender",
        label_encoders["Gender"].classes_
    )

    math = st.number_input(
        "Math Score",
        0,
        100,
        70
    )

    reading = st.number_input(
        "Reading Score",
        0,
        100,
        70
    )

    writing = st.number_input(
        "Writing Score",
        0,
        100,
        70
    )

    attendance = st.slider(
        "Attendance %",
        0,
        100,
        80
    )

    study = st.slider(
        "Study Hours",
        0,
        10,
        3
    )

    parent = st.selectbox(
        "Parental Education",
        label_encoders["Parental_Education"].classes_
    )

    lunch = st.selectbox(
        "Lunch",
        label_encoders["Lunch"].classes_
    )

    prep = st.selectbox(
        "Test Preparation",
        label_encoders["Test_Preparation"].classes_
    )  
    if st.button("Predict"):

        gender = label_encoders["Gender"].transform([gender])[0]
        parent = label_encoders["Parental_Education"].transform([parent])[0]
        lunch = label_encoders["Lunch"].transform([lunch])[0]
        prep = label_encoders["Test_Preparation"].transform([prep])[0]

        sample = pd.DataFrame({

            "Gender": [gender],
            "Math": [math],
            "Reading": [reading],
            "Writing": [writing],
            "Attendance": [attendance],
            "Study_Hours": [study],
            "Parental_Education": [parent],
            "Lunch": [lunch],
            "Test_Preparation": [prep]

        })

        prediction = model.predict(sample)

        result = label_encoders["Performance"].inverse_transform(prediction)

        st.success(f"🎯 Predicted Performance: {result[0]}")

# ==========================================
# AI CHATBOT
# ==========================================

elif menu == "AI Chatbot":

    st.header("🤖 AI Student Assistant")

    st.write("Ask anything about this project.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Show previous chat
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Ask your question...")

    if prompt:

        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.write(prompt)

        q = prompt.lower()

        if q.startswith("hi") or q.startswith("hello") or q.startswith("hey"):
            answer = "👋 Hello! I'm your AI Student Assistant."

        elif any(x in q for x in ["developer","developed","created","made","author"]):
            answer = "👨‍💻 This project was developed by Awantika Singh."

        elif any(x in q for x in ["algorithm","model"]):
            answer = "🤖 This project uses the Random Forest Classifier Machine Learning algorithm."

        elif any(x in q for x in ["accuracy"]):
            answer = "📈 The model gives high prediction accuracy on the trained dataset."

        elif any(x in q for x in ["dataset","data"]):
            answer = """📊 Dataset contains:

• Gender
• Math Score
• Reading Score
• Writing Score
• Attendance
• Study Hours
• Parental Education
• Lunch
• Test Preparation
• Performance"""

        elif any(x in q for x in ["performance","predict"]):
            answer = "🎯 The model predicts whether a student is Fail, Pass or Excellent."

        elif any(x in q for x in ["study","study hours"]):
            answer = "📚 More study hours generally improve student performance."

        elif any(x in q for x in ["attendance"]):
            answer = "📅 Higher attendance usually leads to better academic performance."

        elif any(x in q for x in ["random forest"]):
            answer = "🌳 Random Forest is an ensemble Machine Learning algorithm that combines multiple decision trees."

        elif any(x in q for x in ["streamlit"]):
            answer = "💻 Streamlit is used to build the web interface of this project."

        elif any(x in q for x in ["python"]):
            answer = "🐍 This project is completely developed using Python."

        elif any(x in q for x in ["machine learning","ml"]):
            answer = "🤖 Machine Learning allows the computer to learn patterns from data and make predictions."

        elif any(x in q for x in ["features"]):
            answer = """⭐ Features of this project:

• Student Prediction
• Dashboard
• Visualizations
• AI Chatbot
• Random Forest Model"""

        elif any(x in q for x in ["bye","thank"]):
            answer = "😊 You're welcome. Have a great day!"

        else:
            answer = """🤖 Sorry, I don't know the exact answer.

You can ask questions like:

• Which algorithm is used?
• Who developed this project?
• What is Machine Learning?
• What is Random Forest?
• Tell me about the dataset.
• What are the features?
"""

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        with st.chat_message("assistant"):
            st.write(answer)
# ==========================================
# ABOUT
# ==========================================

elif menu == "About":

    st.header("About Project")

    st.write("""

### AI Student Performance Prediction

This project predicts the academic performance of students using Machine Learning.

Algorithm Used:
- Random Forest Classifier

Libraries:
- Streamlit
- Pandas
- Scikit-Learn
- Plotly

Developed for Academic Submission.

""")