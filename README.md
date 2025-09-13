# 🌍 Air Quality Index (AQI) Prediction App  

This project is a **Streamlit web application** that predicts the **Air Quality Index (AQI)** based on user inputs such as pollutant levels.  
It also provides **interactive visualizations** of the dataset to better understand air pollution trends.  

---

## 🚀 Features  

✅ Upload or use the default `city_day.csv` dataset  
✅ Data Cleaning & Preprocessing  
✅ Train a Machine Learning model (Random Forest)  
✅ Save and load trained model with **Pickle**  
✅ Predict AQI from pollutant values  
✅ Interactive Visualizations using **Matplotlib & Seaborn**  
✅ User-friendly **Streamlit UI**  

---

## 📊 Example Input for Prediction  

| Feature      | Example Value |
|--------------|---------------|
| PM2.5        | 85.0          |
| PM10         | 120.0         |
| NO           | 15.0          |
| NO2          | 32.0          |
| NOx          | 25.0          |
| NH3          | 8.0           |
| CO           | 1.5           |
| SO2          | 12.0          |
| O3           | 18.0          |
| Benzene      | 5.0           |
| Toluene      | 8.0           |
| Xylene       | 2.0           |

---

## 🖥️ Installation & Setup  

1. **Clone the repository**  

```bash
git clone https://github.com/yourusername/aqi-prediction-app.git
cd aqi-prediction-app

2. Create a virtual environment (recommended)

python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows


3. Install dependencies

pip install -r requirements.txt

4. Run the Streamlit app

streamlit run app.py
