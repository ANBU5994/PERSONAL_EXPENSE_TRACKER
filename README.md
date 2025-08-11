# Personal Expense Tracker

A comprehensive web-based personal expense tracker built with Flask, featuring user authentication, interactive dashboards, and Excel export functionality.

## Features

✅ **User Authentication**
- Secure user registration and login using Flask-Login
- Password hashing with Werkzeug security
- Session management

✅ **Dashboard Analytics**
- Total income, expenses, and net balance overview
- Interactive pie chart showing expense categories using Chart.js
- Real-time chart updates via AJAX
- Beautiful, responsive design with Bootstrap

✅ **Transaction Management**
- Add income and expense entries with categories
- Date, amount, and description tracking
- Form validation and error handling
- Recent transactions summary table

✅ **Data Export**
- Download complete transaction history as Excel (.xlsx) files
- Includes summary sheet with totals
- Uses pandas and openpyxl for Excel generation

✅ **Modern UI/UX**
- Responsive design that works on desktop and mobile
- Beautiful gradient backgrounds and card layouts
- Font Awesome icons throughout
- Bootstrap 5 styling

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Bootstrap 5, Font Awesome
- **Charts**: Chart.js
- **Authentication**: Flask-Login
- **Data Export**: pandas, openpyxl

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Quick Start

1. **Clone or download this project**
   ```bash
   cd "PERSONAL EXPENSE TRACKER"
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   - Navigate to `http://localhost:5000`
   - Create a new account or login

## Usage Guide

### Getting Started
1. **Register**: Create a new account with username, email, and password
2. **Login**: Sign in with your credentials
3. **Dashboard**: View your financial overview

### Adding Transactions
1. Use the "Add Transaction" form on the dashboard
2. Select transaction type (Income/Expense)
3. Choose appropriate category
4. Enter amount, date, and optional description
5. Click "Add Transaction"

### Categories

**Income Categories:**
- Salary
- Freelance
- Investment
- Business
- Other Income

**Expense Categories:**
- Food
- Transportation
- Entertainment
- Utilities
- Healthcare
- Shopping
- Education
- Travel
- Other Expense

### Viewing Data
- **Dashboard Cards**: Quick overview of totals
- **Interactive Chart**: Visual breakdown of expense categories
- **Recent Transactions**: Table of latest 10 transactions
- **Excel Export**: Download complete transaction history

### Excel Export
Click the "Download Excel" button to get:
- Complete transaction history
- Summary sheet with totals
- Formatted spreadsheet ready for analysis

## File Structure
```
PERSONAL EXPENSE TRACKER/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── expense_tracker.db    # SQLite database (created automatically)
│
└── templates/
    ├── base.html         # Base template with common elements
    ├── login.html        # Login page
    ├── register.html     # Registration page
    └── dashboard.html    # Main dashboard
```

## Database Schema

### Users Table
- `id`: Primary key
- `username`: Unique username
- `email`: User email address
- `password_hash`: Hashed password

### Transactions Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `type`: 'income' or 'expense'
- `category`: Transaction category
- `amount`: Transaction amount
- `description`: Optional description
- `date`: Transaction date

## Security Features

- **Password Hashing**: Uses Werkzeug's secure password hashing
- **Session Management**: Flask-Login handles user sessions
- **Input Validation**: Server-side validation for all forms
- **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection
- **CSRF Protection**: Can be enhanced with Flask-WTF

## Customization

### Adding New Categories
Edit the `dashboard.html` template to add new categories in the dropdown options.

### Changing Chart Style
Modify the Chart.js configuration in the dashboard template to change chart types (bar, line, etc.).

### UI Themes
Update the CSS in `base.html` to customize colors, gradients, and styling.

## Troubleshooting

### Common Issues

1. **Module Not Found Error**
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Issues**
   - Delete `expense_tracker.db` to reset the database
   - The app will recreate it automatically

3. **Port Already in Use**
   - Change the port in `app.py`: `app.run(debug=True, port=5001)`

4. **Excel Download Not Working**
   - Ensure pandas and openpyxl are installed
   - Check file permissions

## Future Enhancements

Potential improvements for future versions:
- Budget setting and tracking
- Recurring transaction templates
- Multi-currency support
- Advanced filtering and search
- Email reports
- Mobile app
- Bank account integration
- Data import from CSV/Excel

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the Flask and SQLAlchemy documentation
3. Ensure all dependencies are properly installed

Enjoy tracking your expenses! 💰📊
