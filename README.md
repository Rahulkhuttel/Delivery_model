# 🛵 Delivery Time Predictor

Hi! This is my beginner Machine Learning web application that predicts food delivery time (in minutes) based on delivery distance, number of items, and weather conditions.

🔗 **Live Demo:** https://delivery-model-2.onrender.com/

---

## 📌 Features
* **Simple Web Interface:** Clean and easy-to-use form built with HTML and CSS.
* **Real-Time Prediction:** Uses a trained Linear Regression model to calculate estimated delivery minutes.
* **Weather Impact:** Accounts for whether it is clear or raining during delivery.

---

## 🛠️ Technologies Used
* **Python**
* **Pandas** (Data handling)
* **Scikit-Learn** (Linear Regression model & StandardScaler)
* **Joblib** (Saving and loading the trained model)
* **Flask** (Backend web framework)
* **HTML & CSS** (Frontend design)

---

## 📂 Project Structure
```text
Delivery_model/
├── app.py                  # Main Flask application
├── delivery_model.py       # Script used to train and evaluate the ML model
├── export_model.py         # Script to save the trained model using joblib
├── delivery_model.joblib   # Saved machine learning model and scaler
├── delivery.csv            # Dataset used for training
├── requirements.txt        # Python dependencies for deployment
├── templates/
│   └── index.html          # Frontend HTML page
└── static/
    └── style.css           # Styling for the web page
```

---

## 💻 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Delivery_model
   ```

2. **Install the required libraries:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask app:**
   ```bash
   python app.py
   ```

4. **Open in your browser:**
   Go to `http://127.0.0.1:5000`


---

## 🌱 What I Learned
Through this project, I learned how to train a basic regression model, scale numerical features, save a model with `joblib`, connect it to a Flask backend, and deploy a full Python web app online using Render.
