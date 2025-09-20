# Customer Churn Prediction  

[![Streamlit App](https://img.shields.io/badge/Streamlit-App-brightgreen)](https://customer-churn-prediction-pw-5214.streamlit.app/)  

An interactive **Customer Churn Prediction** web app built with **Streamlit**. The project uses machine learning to analyze customer data and predict whether a customer is likely to churn, enabling businesses to take proactive steps to improve customer retention.  

---

## 🔑 Features  

- 📊 **Input form** to enter customer details  
- 🤖 **Machine learning model** for churn prediction  
- ⚡ **Real-time predictions** with churn probability  
- 📈 **Data preprocessing & scaling** for accurate results  
- 🎯 Helps identify **at-risk customers** for retention strategies  

---

## 🛠️ Tech Stack  

- **Frontend:** Streamlit  
- **Backend/Model:** Python, TensorFlow / scikit-learn  
- **Data Handling:** Pandas, NumPy  
- **Model Serialization:** Pickle (.pkl files)  

---

## 🚀 Deployment  

The app is deployed on **Streamlit Cloud**:  
👉 [Customer Churn Prediction App](https://customer-churn-prediction-pw-5214.streamlit.app/)  

---

## 📂 Installation & Usage  

1. **Clone the repository**  
   ```bash
   git clone https://github.com/your-username/Customer-Churn-Prediction.git
   cd Customer-Churn-Prediction
   ```

2. **Install dependencies**  
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**  
   ```bash
   streamlit run app.py
   ```

4. Open your browser at `http://localhost:8501/`  

---

## 📊 Workflow  

1. **Data Preprocessing**  
   - Label Encoding & One-Hot Encoding  
   - Feature Scaling using StandardScaler  

2. **Model Training**  
   - Trained with TensorFlow/Scikit-learn models  
   - Saved models and scalers with `.pkl` and `.h5`  

3. **Prediction**  
   - User inputs → preprocessing → model → churn probability output  

---

## 💡 Use Cases  

- 📌 Predict customer churn in telecom, banking, SaaS, etc.  
- 📌 Support **retention campaigns** with data-driven insights  
- 📌 Optimize **marketing & loyalty programs**  
- 📌 Identify churn-prone segments early  

---

## 🤝 Contributing  

Contributions are welcome!  
- Fork the repo  
- Create a feature branch  
- Submit a pull request 🎉  

---

## 📜 License  

This project is licensed under the **MIT License**.  
