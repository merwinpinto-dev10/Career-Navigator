# Personal Career Navigator - Quick Start Guide

## 🚀 Running the Application

### **Option 1: Double-Click the Batch File (Easiest)**
Simply double-click `start_servers.bat` in the project folder.

This will:
- Open 2 terminal windows
- Start the Recommendation Server (Port 5000)
- Start the Authentication Server (Port 5001)

Then open your browser to: **http://localhost:5000/index.html**

---

### **Option 2: Manual Terminal Commands**

**Open Terminal 1:**
```bash
cd C:\Users\merwy\Desktop\Hackathon\Personal_Career_Navigator
python recommendation/app.py
```

**Open Terminal 2 (new window):**
```bash
cd C:\Users\merwy\Desktop\Hackathon\Personal_Career_Navigator
python auth/auth_server.py
```

---

## 🌐 Access the Application

Once both servers are running, open your browser and visit:

**Landing Page:** http://localhost:5000/index.html

---

## 📋 All Available Pages

- **Landing Page:** http://localhost:5000/index.html
- **Register:** http://localhost:5000/register.html
- **Dashboard:** http://localhost:5000/dashboard.html
- **Career Quiz:** http://localhost:5000/career_quiz.html
- **Recommendations:** http://localhost:5000/recommendations.html
- **Aptitude Test:** http://localhost:5000/aptitude_test.html
- **Trivia Quiz:** http://localhost:5000/trivia.html
- **Career Profile:** http://localhost:5000/career_profile.html?id=1

---

## ⏹️ Stopping the Servers

Press `Ctrl+C` in each terminal window to stop the servers.

---

## ✅ Quick Test

1. ✅ Start both servers
2. ✅ Open http://localhost:5000/index.html
3. ✅ Click "Get Started" → Register account
4. ✅ Login with your credentials
5. ✅ Take the career quiz
6. ✅ View your recommendations!

---

## 🐛 Troubleshooting

**"Port already in use" error:**
- Kill any Python processes running on ports 5000 or 5001
- Or change the port in `app.py` and `auth_server.py`

**Can't connect to server:**
- Make sure both servers show "Running on http://..." in terminal
- Check for any error messages in the terminal

**Import errors:**
- Run: `pip install Flask Flask-Cors pandas numpy scikit-learn Werkzeug`

---

Enjoy your Personal Career Navigator! 🎯
