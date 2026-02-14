# Personal Career Navigator - Testing Guide

## 🎉 Your Application is Running!

Both backend servers are now running successfully:

- **Recommendation Server**: `http://localhost:5000`
- **Authentication Server**: `http://localhost:5001`

---

## 🚀 Quick Start Testing

### **Step 1: Open the Landing Page**
Open your web browser and navigate to:
```
http://localhost:5000/index.html
```

You should see the beautiful landing page with the hero section and features.

### **Step 2: Register a New Account**
1. Click **"Get Started"** or **"Sign Up"** button
2. Fill in the registration form:
   - Full Name: `Your Name`
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `password123`
3. Click **"Create Account"**

### **Step 3: Login**
1. After registration, go back to landing page or use the login modal
2. Login with:
   - Username: `testuser`
   - Password: `password123`
3. You'll be redirected to the dashboard

### **Step 4: Explore the Dashboard**
You should see:
- Sidebar navigation
- Quick action cards
- Statistics overview
- Popular career paths

### **Step 5: Take the Career Quiz**
1. Click **"Career Quiz"** in the sidebar or quick action
2. Answer all 10 questions about your:
   - Interests
   - Skills
   - Work preferences
   - Education level
3. Click **"View Recommendations"** when complete

### **Step 6: View Recommendations**
1. You'll see personalized career matches with:
   - Match percentage
   - Why it matches you
   - Salary range
   - Required skills
2. Browse all careers with search and filter

### **Step 7: Try the Aptitude Test**
1. Navigate to **"Aptitude Test"** from sidebar
2. Complete 10 questions within 15 minutes
3. Get instant feedback and scoring

### **Step 8: Play Trivia Quiz**
1. Navigate to **"Trivia Quiz"**
2. Answer career-related questions
3. Get your score

### **Step 9: View Career Profiles**
1. Click **"Learn More"** on any career card
2. See detailed information:
   - Full description
   - Salary range & growth rate
   - Required skills
   - Personality fit
   - Related careers

---

## 🧪 Testing Checklist

- [ ] Landing page loads with all styling
- [ ] User registration works
- [ ] User login works
- [ ] Dashboard displays correctly
- [ ] Career quiz functions properly
- [ ] Recommendations are generated
- [ ] Search and filter work
- [ ] Aptitude test timer works
- [ ] Trivia quiz scoring works
- [ ] Career profile pages load
- [ ] Logout works

---

## 🐛 Troubleshooting

### Issue: Page doesn't load
**Solution**: Make sure both servers are running:
```bash
# Terminal 1 - Recommendation Server
python recommendation/app.py

# Terminal 2 - Authentication Server
python auth/auth_server.py
```

### Issue: CORS errors in browser console
**Solution**: This is normal during development. Flask-CORS is configured to handle this.

### Issue: "Module not found" errors
**Solution**: Reinstall dependencies:
```bash
pip install Flask Flask-Cors pandas numpy scikit-learn Werkzeug
```

### Issue: Can't register users
**Solution**: Make sure `auth/users_database.json` exists and is valid JSON.

---

## 📝 Test User Credentials

You can also use these pre-configured test users (from `data/sample_users.json`):

| Username | Password | Profile Type |
|----------|----------|--------------|
| demo_user | password | Tech-focused |
| student_user | password | Healthcare |
| creative_user | password | Creative |

---

## 🌐 URLs Reference

| Page | URL |
|------|-----|
| Landing | http://localhost:5000/index.html |
| Register | http://localhost:5000/register.html |
| Dashboard | http://localhost:5000/dashboard.html |
| Career Quiz | http://localhost:5000/career_quiz.html |
| Recommendations | http://localhost:5000/recommendations.html |
| Aptitude Test | http://localhost:5000/aptitude_test.html |
| Trivia Quiz | http://localhost:5000/trivia.html |
| Career Profile | http://localhost:5000/career_profile.html?id=1 |

---

## 🔍 API Endpoints (for testing with Postman/curl)

### Recommendation API (Port 5000)
- `GET /api/careers` - Get all careers
- `GET /api/career/:id` - Get specific career
- `POST /api/recommend` - Get recommendations
- `GET /api/search?q=term` - Search careers
- `GET /api/stats` - Get statistics

### Authentication API (Port 5001)
- `POST /api/auth/register` - Register user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/check` - Check auth status
- `GET /api/user/profile` - Get user profile

---

## ✅ Expected Results

### After Registration:
- User created in `auth/users_database.json`
- Redirected to dashboard
- Session created

### After Quiz:
- Recommendations stored in localStorage
- Career matches displayed with percentages
- Skills and interests extracted

### Career Recommendations Should Show:
- Top 3-5 matching careers
- Match scores (80%+)
- Reasons why it matches
- Detailed career information

---

## 🎨 What to Look For

✨ **Design Quality:**
- Modern gradient backgrounds
- Smooth animations
- Responsive layouts
- Interactive hover effects
- Professional color scheme (purple/blue gradients)

⚡ **Functionality:**
- Forms validate input
- API calls work
- Data persists
- Navigation works smoothly
- Modals open/close correctly

---

Happy Testing! 🚀
