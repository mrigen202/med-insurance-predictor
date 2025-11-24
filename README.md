## 🎯 Purpose of the Project
This project was built as part of my learning journey in **Machine Learning & Web App Development**.  
It demonstrates how a trained ML model can be deployed using **Streamlit Cloud** for real-world prediction.

---

## 👨‍🎓 About the Author
**Mrigen Boro**  
Student & ML Enthusiast  
📍 India

> I'm exploring machine learning and deployment platforms, and this project helped me understand how data science models can be turned into practical web applications.

---

## ⭐ Support
If this project helped you or inspired you, please ⭐ star the repository on GitHub.  
Your feedback motivates my learning journey 😊
# 💰 Medical Insurance Cost Predictor (ML + Streamlit)

An interactive **Machine Learning Web Application** that predicts **annual medical insurance charges** based on factors such as **age, BMI, number of children, gender, smoking status, and region**.  
Built using **Python, Scikit-Learn, and Streamlit**.

---

## 🔗 Live Demo

🚀 **Use the app online — no installation required:**  
👉 https://med-insurance-predictor-ctbk.streamlit.app/

---

## 🎯 Objective

Healthcare costs vary widely based on lifestyle and personal health data.  
This project helps estimate **insurance premium charges per year** using a predictive ML model.

---

## 📌 Features

✔ Real-time prediction of **annual insurance cost**  
✔ User-friendly and modern Streamlit UI  
✔ Trained ML model using actual medical insurance dataset  
✔ Fully deployed on Streamlit Cloud  

---

## 🧠 Technologies Used

| Technology | Purpose |
|-----------|---------|
| Python | Programming |
| Scikit-Learn | Machine Learning Model |
| Pandas / NumPy | Data Processing |
| Streamlit | Web Application |
| Pickle | Model Saving |

---
## In the terminal
streamlit run app.py

## 📂 Project Structure

│── app.py # Streamlit UI and prediction script
│── model.pkl # Trained ML model
│── requirements.txt # Required dependencies
│── README.md
└── dataset.csv


---

## 🛠 Installation & Run Locally

> 🧑‍💻 Use this if you want to run the project on your own computer.

### 1️⃣ Clone the repository
```bash
git clone https://github.com/mrigen202/medical-insurance-predictor.git
cd medical-insurance-predictor

---

### After cloning, add the remaining lines (recommended)

```md
### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

Dataset Information

Dataset source: Medical Cost Personal Dataset (Kaggle)
Contains 1338 rows, 7 columns
Target column: charges

How It Works

User enters personal info (age, gender, BMI, etc.)

Data is processed and passed to the ML model

App displays estimated annual insurance charge
