# app.py
import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import seaborn as sns

# Load trained model
with open("aqi_model.pkl", "rb") as f:
    model_data = pickle.load(f)

model = model_data["model"]
features = model_data["features"]

st.set_page_config(page_title="Air Quality Prediction", layout="wide")
st.title("🌍 Air Quality Prediction & Analysis Dashboard")

# Sidebar
st.sidebar.header("📂 Upload Data")
uploaded_file = st.sidebar.file_uploader("Upload city_day.csv", type=["csv"])

# ================== Data Visualizations ==================
if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    st.subheader("📊 Dataset Preview")
    st.write(data.head())

    # Keep Date for trend visualization
    date_data = None
    if "Date" in data.columns:
        data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
        date_data = data["Date"]

    # Preprocess same way as training
    data = data.drop(['City', 'Date', 'AQI_Bucket'], axis=1, errors='ignore')
    data = data.dropna(subset=['AQI'])
    data = data.fillna(0)

    # ================== Visuals ==================
    st.subheader("📈 Visual Insights")

    # 1. AQI Distribution
    fig, ax = plt.subplots()
    sns.histplot(data['AQI'], bins=30, kde=True, ax=ax, color="skyblue")
    ax.set_title("AQI Distribution")
    st.pyplot(fig)

    # 2. Correlation Heatmap
    fig, ax = plt.subplots(figsize=(10, 6))
    corr = data.corr()
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Correlation Heatmap")
    st.pyplot(fig)

    # 3. Feature Importance (from trained model)
    importances = model.feature_importances_
    feature_df = pd.DataFrame({"Feature": features, "Importance": importances}).sort_values(by="Importance", ascending=False)

    fig, ax = plt.subplots()
    sns.barplot(x="Importance", y="Feature", data=feature_df, ax=ax, palette="viridis")
    ax.set_title("Feature Importance (RandomForest)")
    st.pyplot(fig)

    # 4. AQI Trend Over Time (if Date exists)
    if date_data is not None:
        trend_df = pd.DataFrame({"Date": date_data, "AQI": data['AQI']}).dropna()
        fig, ax = plt.subplots(figsize=(10, 5))
        trend_df.groupby("Date")["AQI"].mean().plot(ax=ax, color="purple")
        ax.set_title("AQI Trend Over Time")
        ax.set_ylabel("AQI")
        st.pyplot(fig)

# ================== Prediction Section ==================
st.subheader("🔮 Predict AQI for Custom Inputs")

# Collect user input for each feature
input_data = {}
for col in features:
    input_data[col] = st.number_input(f"Enter {col}", value=0.0)

# Convert to DataFrame
input_df = pd.DataFrame([input_data])

# Prediction button
if st.button("Predict AQI"):
    prediction = model.predict(input_df)[0]
    st.success(f"Predicted AQI: {prediction:.2f}")

    # Category Mapping
    if prediction <= 50:
        category = "Good 😀"
    elif prediction <= 100:
        category = "Satisfactory 🙂"
    elif prediction <= 200:
        category = "Moderate 😐"
    elif prediction <= 300:
        category = "Poor 😷"
    elif prediction <= 400:
        category = "Very Poor 🤢"
    else:
        category = "Severe ☠️"

    st.info(f"AQI Category: {category}")
