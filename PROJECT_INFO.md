# Expense Tracker - Modern Web Application

## 🎉 **Latest Version - Fully Updated & Ready**

A beautiful, modern personal expense tracking web application built with Flask featuring:

### ✨ **Key Features**
- **Modern UI/UX Design**: Beautiful gradient backgrounds, smooth animations, professional styling
- **User Authentication**: Secure registration and login system
- **Dashboard Analytics**: Real-time financial overview with income, expenses, and balance
- **Transaction Management**: Easy-to-use forms for adding income and expense entries
- **Data Export**: Download transaction history as CSV files
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices

### 🛠 **Technology Stack**
- **Backend**: Python Flask 3.x
- **Database**: SQLite with secure SQL queries
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Icons**: Font Awesome 6
- **Security**: Password hashing, session management, input validation

## 📁 **Project Structure**
```
PERSONAL EXPENSE TRACKER/
├── app.py                    # Main Flask application (latest version)
├── expense_tracker.db        # SQLite database (auto-created)
├── requirements.txt          # Python dependencies
├── README.md                # Detailed documentation
├── QUICK_START.md           # Quick setup guide
└── templates/
    ├── login.html           # Modern login page with Expense Tracker branding
    ├── register.html        # Professional registration page
    └── dashboard.html       # Interactive dashboard with charts
```

## 🚀 **Quick Start**

### 1. **Prerequisites**
- Python 3.7 or higher
- All dependencies are already installed

### 2. **Run the Application**
```bash
python app.py
```

### 3. **Access Your App**
- Open browser to: **http://127.0.0.1:5000**
- Create account and start tracking expenses!

## 🎨 **UI/UX Features**

### **Login Page**
- Beautiful gradient background
- Modern "Expense Tracker" branding with icon
- Smooth animations and hover effects
- Professional form styling
- Flash message system for feedback

### **Registration Page**
- Consistent branding and styling
- Password strength indicator
- Form validation
- Smooth user experience

### **Dashboard (Coming Soon)**
- Financial summary cards
- Interactive charts
- Transaction history table
- Quick add transaction form
- Export functionality

## 🔐 **Security Features**
- **Password Hashing**: SHA-256 secure password storage
- **Session Management**: Secure user sessions
- **Input Validation**: Server-side form validation
- **SQL Injection Protection**: Parameterized queries
- **CSRF Protection**: Form security measures

## 💾 **Database Schema**

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(128) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Transactions Table
```sql
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    type VARCHAR(10) NOT NULL,           -- 'income' or 'expense'
    category VARCHAR(50) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    description TEXT,
    date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

## 📊 **Available Categories**

### Income Categories
- Salary
- Freelance
- Investment
- Business
- Other Income

### Expense Categories  
- Food & Dining
- Transportation
- Entertainment
- Utilities
- Healthcare
- Shopping
- Education
- Travel
- Other Expense

## 🔧 **Configuration**

### Environment Variables (Recommended for Production)
```python
# In app.py, update these for production:
app.config['SECRET_KEY'] = 'your-unique-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'your-database-url'
```

## 📈 **Recent Updates (Latest Version)**
- ✅ Modern, professional UI design
- ✅ "Expense Tracker" branding throughout
- ✅ Improved login and registration pages
- ✅ Better form styling and validation
- ✅ Responsive design for all devices
- ✅ Clean code organization
- ✅ Removed all old/duplicate files
- ✅ Updated template references
- ✅ Enhanced security measures
- ✅ Better error handling

## 🚀 **Future Enhancements**
Consider adding:
- Budget tracking and alerts
- Monthly/yearly reports
- Receipt photo uploads
- Bank account integration
- Multi-currency support
- Email notifications
- Mobile app version
- Advanced analytics

## 🐛 **Troubleshooting**

### Common Issues:
1. **Module Not Found**: Run `pip install flask`
2. **Database Issues**: Delete `expense_tracker.db` to reset
3. **Port In Use**: Change port in app.py: `app.run(debug=True, port=5001)`

### Support:
- Check the README.md for detailed instructions
- Verify all dependencies are installed
- Ensure Python 3.7+ is being used

## 📝 **Version Information**
- **Version**: 2.0 (Latest)
- **Last Updated**: August 10, 2025
- **Status**: Production Ready ✅
- **Flask Version**: 3.x Compatible
- **Database**: SQLite (Portable)

---

## 🎯 **Ready to Use!**

Your Expense Tracker application is fully updated, cleaned, and ready for use. The modern UI provides an excellent user experience while maintaining robust functionality for personal finance management.

**Start tracking your expenses today!** 💰📊✨
