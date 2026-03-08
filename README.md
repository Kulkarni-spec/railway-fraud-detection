
# 🚄 AI-Powered Railway Ticket Fraud Detector

**Tech for Good Hackathon Project**

Detect and prevent ticket fraud in Indian Railways using an AI-powered Random Forest Classifier. This project identifies suspicious bookings in real-time, helping ensure fair access and reduce black marketing.

---

## 📑 Table of Contents

- [Problem Statement](#-problem-statement)
- [Solution Overview](#-solution-overview)
- [Installation](#-installation)
- [Usage](#-usage)
- [Demo](#-demo)
- [Social Impact](#-social-impact)
- [Folder Structure](#-folder-structure)
- [License](#-license)

---

## 🎯 Problem Statement

Indian Railways serves over **23 million passengers daily** but faces widespread **ticket fraud** (Tatkal hoarding, black marketing, bots). This causes revenue losses of **₹100–500 crore annually** and denies fair access to low-income travelers. Our system ensures **equitable ticket distribution** by identifying fraudulent patterns like **high-value Tatkal bookings at odd hours**.

---

## 💡 Solution Overview

- **Model:** Random Forest Classifier trained on simulated ticket booking data
- **Inputs:** Booking type, ticket price, account balance, monthly spend, early morning flag, booking hour
- **Outputs:** Fraud probability & verdict (Fraudulent / Legitimate)
- **Tech Stack:** Python, Scikit-learn, Pandas, NumPy, Streamlit, Joblib
- **Deployment:** Local (VS Code + Streamlit)

**Key Features:**

- Interactive Streamlit UI for entering booking details
- Real-time fraud probability & verdict
- Optional fraud heatmap visualization by hour
- Social impact messaging for “Tech for Good”

---


## ⚙️ Installation (Full Setup for a New Laptop)

1. **Install Python 3.8+**
	- Download and install Python from the [official website](https://www.python.org/downloads/).
	- During installation, check "Add Python to PATH".

2. **Clone the repository:**
	```bash
	git clone <your-repo-url>
	cd railway-fraud-detector
	```

3. **Create a virtual environment** (recommended):
	```bash
	python -m venv venv
	venv\Scripts\activate   # Windows
	# or
	source venv/bin/activate  # Linux/macOS
	```

4. **Upgrade pip (recommended):**
	```bash
	python -m pip install --upgrade pip
	```

5. **Install all dependencies:**
	```bash
	pip install pandas numpy scikit-learn streamlit joblib
	```

6. **Ensure the model file exists:**
	- `fraud_model.joblib` (generated from `train_model.py`)

7. *(Optional)* **Add dataset for heatmap:**
	- `data/PS_20174392719_1491204439457_log.csv`

---

---

## 🧠 Usage

1. **Train the model**
	```bash
	python train_model.py
	```
	This will generate `fraud_model.joblib`.

2. **Test predictions**
	```bash
	python test_model.py
	```

3. **Launch Streamlit App**
	```bash
	streamlit run app.py
	```
	Open the displayed URL (usually http://localhost:8501) to interact with the app.

---

## 📊 Demo

| Input Scenario                        | Prediction    |
|---------------------------------------|---------------|
| Tatkal, Early Morning, High Ticket    | 🚨 Fraudulent |
| Normal Booking, Midday, Regular Price | ✅ Legitimate |

---

## 👥 Social Impact

- Ensures fair ticket access for low-income and daily commuters
- Reduces black marketing and bots
- Promotes trust and transparency in public transport
- Supports policy makers & IRCTC in monitoring fraudulent activity

---

## 🛠️ Folder Structure

```text
railway-fraud-detector/
│
├── app.py               # Streamlit web UI
├── train_model.py       # Script to train Random Forest model
├── test_model.py        # Script to test example predictions
├── fraud_model.joblib   # Saved trained model
└── data/                # Data files (e.g., CSV for heatmap)
```

---

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.

---

bash
Copy code
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Linux/macOS
Install dependencies:

bash
Copy code
pip install pandas numpy scikit-learn streamlit joblib
Make sure the model file exists:

bash
Copy code
fraud_model.joblib  # generated from train_model.py
(Optional) Add dataset for heatmap:

kotlin
Copy code
data/PS_20174392719_1491204439457_log.csv
🧠 Usage
1. Train the model
bash
Copy code
python train_model.py
This will generate fraud_model.joblib.

2. Test predictions
bash
Copy code
python test_model.py
3. Launch Streamlit App
bash
Copy code
streamlit run app.py
Open the displayed URL (usually http://localhost:8501) to interact with the app.

📊 Demo
Input Scenario	Prediction
Tatkal, Early Morning, High Ticket	🚨 Fraudulent
Normal Booking, Midday, Regular Price	✅ Legitimate

👥 Social Impact
Ensures fair ticket access for low-income and daily commuters

Reduces black marketing and bots

Promotes trust and transparency in public transport

Supports policy makers & IRCTC in monitoring fraudulent activity

🛠️ Folder Structure
bash
Copy code
railway-fraud-detector/
│
├── train_model.py       # Script to train Random Forest model
├── test_model.py        # Script to test example predictions
├── app.py               # Streamlit web UI
├── fraud_model.joblib   # Saved trained model
└── data/        