# Smart Triage AI - Quick Start Guide

## 🚀 5-Minute Quick Start

### For Windows Users

1. **Open Command Prompt or PowerShell**
   - Navigate to the `triage-ai` folder

2. **Run the setup script:**
   ```bash
   setup.bat
   ```
   This will:
   - Create a virtual environment
   - Install all dependencies
   - Preprocess the dataset

3. **Start the application:**
   ```bash
   python app.py
   ```

4. **Open in browser:**
   - Visit: `http://localhost:5000`

---

### For Linux/Mac Users

1. **Open Terminal**
   - Navigate to the `triage-ai` folder

2. **Run the setup script:**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   source venv/bin/activate
   ```
   This will:
   - Create a virtual environment
   - Install all dependencies
   - Preprocess the dataset

3. **Start the application:**
   ```bash
   python app.py
   ```

4. **Open in browser:**
   - Visit: `http://localhost:5000`

---

## 👤 Demo Login Credentials

After registration, you can create any test account. Or test with:
- **Email:** `demo@test.com`
- **Password:** `demo123`

---

## 📋 Demo Workflow

1. **Register/Login**
   - Create account on Registration page
   - Or use credentials above

2. **Access Dashboard**
   - View welcome message
   - See emergency guidelines
   - Click "Start New Triage Assessment"

3. **Complete Symptom Form**
   - Enter age
   - Select symptoms (checkboxes)
   - Choose blood pressure status
   - Click "Assess Urgency"

4. **View Results**
   - See urgency level (color-coded)
   - Read explanations for classification
   - View recommended actions
   - See risk factors identified

---

## 🧪 Quick Test Cases

### Test Case 1: HIGH Urgency
```
Age: 55
Symptoms: ✓ Fever, ✓ Difficulty Breathing
Blood Pressure: High
Expected Result: 🚨 HIGH urgency with emergency recommendations
```

### Test Case 2: MEDIUM Urgency
```
Age: 30
Symptoms: ✓ Fever, ✓ Fatigue
Blood Pressure: Normal
Expected Result: ⚠️ MEDIUM urgency with appointment recommendation
```

### Test Case 3: LOW Urgency
```
Age: 25
Symptoms: (none selected)
Blood Pressure: Normal
Expected Result: ✓ LOW urgency with home monitoring recommendation
```

---

## ⚙️ Manual Setup (If Script Fails)

If the setup script doesn't work, follow these steps manually:

### Create Virtual Environment
```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Preprocess Dataset
```bash
python preprocess_data.py
```

### Start Application
```bash
python app.py
```

---

## 🔧 Troubleshooting

### Port 5000 Already in Use
Edit `app.py`, last line, change port number:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Module Not Found Error
Make sure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### Database Error
Delete the existing database file and restart:
```bash
rm triage_users.db
python app.py
```

### Dataset Not Found
Ensure preprocessing was run:
```bash
python preprocess_data.py
```

---

## 📚 Files Overview

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application |
| `rules.py` | Rule-based triage engine |
| `preprocess_data.py` | Dataset preprocessing |
| `train_model.py` | Optional ML model training |
| `templates/` | HTML pages |
| `static/style.css` | Styling |
| `datasets/` | Data files |
| `datasets/triage_ready.csv` | Processed dataset |
| `triage_users.db` | User database (created on first run) |

---

## 🎓 Optional: Train ML Model

To train the optional Decision Tree model:

```bash
pip install matplotlib joblib
python train_model.py
```

This creates a model in `models/triage_model.pkl` and visualizes the decision tree.

---

## 📖 Full Documentation

For detailed information, see [README.md](README.md)

---

## ✅ What Should Happen

After visiting `http://localhost:5000`, you should see:

1. **Login/Register Page**
   - Professional design with gradient header
   - Input fields for email and password
   - Links to register or login
   - Medical disclaimer at bottom

2. **Dashboard**
   - Welcome message
   - Information cards about the system
   - Emergency warning guidelines
   - Large "Start New Triage Assessment" button
   - Medical disclaimer banner

3. **Symptom Form**
   - Age input field
   - Symptom checkboxes with descriptions
   - Blood pressure dropdown
   - Large "Assess Urgency" button
   - Form validation on submit

4. **Results Page**
   - Color-coded urgency level
   - Clear explanations
   - Recommended actions
   - Risk factors identified
   - Medical guidelines
   - Buttons to start new assessment or return to dashboard

---

## 🎉 Success!

If you see all these pages with proper styling and can:
- Register and login
- Fill the symptom form
- See urgency results
- Navigate between pages

**Congratulations! Smart Triage AI is working correctly!** 🚀

---

## 💡 Tips for Hackathon Demo

1. **Pre-Create Test Account**
   - Before demoing, create account: `demo@test.com / test123`
   - Easier to quickly login during presentation

2. **Use High Urgency Test Case**
   - Demonstrates clearest functionality
   - Shows emergency recommendations
   - Most visually impactful result

3. **Show Mobile View**
   - Press F12 in browser
   - Toggle device toolbar (Ctrl+Shift+M)
   - Demonstrates responsive design

4. **Emphasize Key Features**
   - Rule-based (not just ML)
   - Privacy-first (no data storage)
   - Medical ethical standards
   - Explainable results

5. **Talk About Extensions**
   - Hospital integration
   - Telemedicine platforms
   - Mobile app version
   - Multi-language support

---

**Last Updated:** February 2026  
**Version:** 1.0.0  
**Ready for:** Hackathon Demo ✅
