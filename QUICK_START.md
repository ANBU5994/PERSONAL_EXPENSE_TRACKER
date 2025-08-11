# Personal Expense Tracker - Quick Start Guide

🎉 **Your Flask expense tracker is now running at: http://127.0.0.1:5000**

## ✅ What's Been Built

Your complete personal expense tracker web application includes:

### 🔐 **Authentication System**
- User registration with validation
- Secure login/logout using sessions
- Password hashing for security

### 📊 **Dashboard Features**
- **Summary Cards**: Total income, expenses, and net balance
- **Interactive Chart**: Visual pie chart of expense categories using Chart.js
- **Recent Transactions**: Table showing last 10 transactions
- **AJAX Updates**: Charts update without page refresh

### 💰 **Transaction Management**
- Add income/expense entries with:
  - Type selection (Income/Expense)
  - Category dropdown (changes based on type)
  - Amount, date, and description
  - Form validation and error handling

### 📁 **Data Export**
- Download transactions as CSV file
- Includes summary totals
- Automatic filename with date

### 🎨 **Modern UI/UX**
- Responsive Bootstrap 5 design
- Beautiful gradient backgrounds
- Font Awesome icons
- Mobile-friendly interface

## 📂 Project Structure

```
PERSONAL EXPENSE TRACKER/
├── app_simple.py          # Main Flask application (simplified, working version)
├── app.py                 # Original Flask app (requires additional packages)
├── requirements.txt       # Python dependencies
├── README.md             # Detailed documentation
├── expense_tracker.db    # SQLite database (auto-created)
└── templates/
    ├── base.html         # Base template with navigation
    ├── login.html        # Login page
    ├── register.html     # Registration page
    └── dashboard.html    # Main dashboard
```

## 🚀 How to Use

### 1. **First Time Setup**
1. Open your browser to `http://127.0.0.1:5000`
2. Click "Sign up here" to create a new account
3. Fill in username, email, and password (min 6 characters)
4. Login with your credentials

### 2. **Adding Transactions**
1. On the dashboard, use the "Add Transaction" form
2. Select Income or Expense
3. Choose appropriate category (updates based on type)
4. Enter amount and date
5. Add optional description
6. Click "Add Transaction"

### 3. **Viewing Your Data**
- **Summary Cards**: See totals at the top of dashboard
- **Chart**: Visual breakdown of expense categories
- **Transaction Table**: Recent activity
- **Export**: Download all data as CSV

### 4. **Categories Available**

**Income Categories:**
- Salary, Freelance, Investment, Business, Other Income

**Expense Categories:**
- Food, Transportation, Entertainment, Utilities, Healthcare, Shopping, Education, Travel, Other Expense

## 🛠 Technical Details

### **Database Schema**
- **Users**: id, username, email, password_hash
- **Transactions**: id, user_id, type, category, amount, description, date

### **Security Features**
- Password hashing with SHA-256
- Session-based authentication
- Input validation and sanitization
- SQL injection protection with parameterized queries

### **Technologies Used**
- **Backend**: Python Flask, SQLite3
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Charts**: Chart.js for interactive visualizations
- **Icons**: Font Awesome

## 🔄 Making Changes

### **To Stop the Server**
Press `Ctrl+C` in the terminal

### **To Restart**
Run: `python app_simple.py` in the project directory

### **To Reset Database**
Delete `expense_tracker.db` file - it will be recreated automatically

### **To Add New Categories**
Edit the `<option>` tags in `templates/dashboard.html`

### **To Customize Styling**
Modify CSS in `templates/base.html`

## 📈 Features Implemented

✅ User authentication with registration/login  
✅ SQLite database with proper schema  
✅ Dashboard with income/expense summaries  
✅ Interactive Chart.js visualizations  
✅ Transaction form with validation  
✅ CSV export functionality  
✅ Responsive Bootstrap design  
✅ AJAX chart updates  
✅ Session management  
✅ Error handling and flash messages  
✅ Recent transactions table  

## 🔮 Future Enhancements

Consider adding:
- Budget tracking and alerts
- Monthly/yearly expense reports
- Data import from CSV
- Recurring transactions
- Category customization
- Multi-currency support
- Email reports
- Mobile app

## 🐛 Troubleshooting

**If the app won't start:**
1. Make sure you're in the correct directory
2. Check that Flask is installed: `pip install Flask`
3. Try: `python -c "import flask; print('Flask installed')`

**If login doesn't work:**
1. Clear browser cookies
2. Try registering a new account
3. Check terminal for error messages

**Database issues:**
1. Delete `expense_tracker.db`
2. Restart the application

## 📝 Notes

- This is a development server - don't use in production
- Data is stored locally in SQLite database
- CSV export works without external dependencies
- For Excel export, install pandas and openpyxl packages

**Your expense tracker is ready to use! Start by creating an account and adding your first transaction.** 💰📊
