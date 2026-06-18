# 🛡️ CyberShield AI
### Machine Learning Based Scam SMS and Fraud Call Detection System

## 📌 Project Overview

CyberShield AI is a cyber security web application that helps users identify scam SMS messages and fraudulent phone calls.

The system uses:

- 🤖 Machine Learning (Multinomial Naive Bayes) for SMS scam detection
- 📞 Rule-Based Detection for fraud call identification
- 🌐 Flask Web Framework for deployment
- 🎨 HTML & CSS for user-friendly interface

The goal of this project is to improve cyber awareness and protect users from common online scams and fraudulent communications.

---

## 🚀 Features

### SMS Scam Detection
- Detects spam and scam SMS messages
- Uses Machine Learning model trained on SMS spam dataset
- Classifies messages as:
  - Safe SMS
  - Scam SMS

### Fraud Call Detection
- Detects suspicious phone numbers
- Identifies fraud-related keywords
- Classifies calls as:
  - Safe Call
  - Fraud Call
  - Reported Spam Number

### User-Friendly Web Interface
- Clean and responsive design
- Easy message and call verification
- Instant results

---

## 🏗️ Project Architecture

```text
User Input
      │
      ▼

+----------------------+
| SMS Detection Module |
| (Machine Learning)   |
+----------------------+
      │
      ▼
 Safe / Scam

      OR

+----------------------+
| Call Detection       |
| (Rule-Based System)  |
+----------------------+
      │
      ▼
 Safe / Fraud
```

---

## 🛠 Technologies Used

- Python
- Flask
- HTML
- CSS
- Scikit-Learn
- Pandas
- NumPy
- Pickle

---

## 📂 Project Structure

```text
AI_Scam_SMS_Project_Final
│
├── app.py
├── spam_model.pkl
├── spam_numbers.txt
├── requirements.txt
│
├── static
│   └── style.css
│
├── templates
│   └── index.html
│
└── Screenshots
```

---

## 🤖 Machine Learning Model

### Algorithm Used

- CountVectorizer
- Multinomial Naive Bayes

### Training Dataset

- SMS Spam Collection Dataset

### Model Workflow

```text
Dataset
   │
   ▼
Text Preprocessing
   │
   ▼
CountVectorizer
   │
   ▼
Multinomial Naive Bayes
   │
   ▼
spam_model.pkl
```

---

## 📸 Screenshots

### Home Page
C:\Users\lenovo\Desktop\AI_Scam_SMS_Project_Final\screenshots\home page.png
### Scam SMS Detection
C:\Users\lenovo\Desktop\AI_Scam_SMS_Project_Final\screenshots\input 1.png

### Fraud Call Detection
C:\Users\lenovo\Desktop\AI_Scam_SMS_Project_Final\screenshots\input 2.png

### Safe Call Detection
C:\Users\lenovo\Desktop\AI_Scam_SMS_Project_Final\screenshots\output 1.png
---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/CyberShield-AI.git
```

### Navigate to Project Folder

```bash
cd CyberShield-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## 📊 Future Enhancements

- Real-time call monitoring
- Voice scam detection using AI
- Deep Learning based SMS classification
- Mobile application integration
- Live spam number database

---

## 👩‍💻 Team Members

### Member 1
Frontend Development (HTML, CSS, UI Design)

### Member 2
Backend Development (Flask Integration)

### Member 3
Machine Learning Model Development

### Member 4
Testing, Documentation and Deployment

---

## 🎯 Conclusion

CyberShield AI provides a practical solution for detecting scam SMS messages and fraudulent calls. By combining Machine Learning and Rule-Based Detection techniques, the system helps users improve cyber awareness and avoid common digital frauds.

---

## 📜 License

This project is developed for educational and academic purposes.