from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file, session
import sqlite3
import hashlib
import os
import csv
import io
from datetime import datetime
from functools import wraps

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

# Database initialization
def init_db():
    conn = sqlite3.connect('expense_tracker.db')
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    
    # Create transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            date DATE NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Helper functions
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, password_hash):
    return hashlib.sha256(password.encode()).hexdigest() == password_hash

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def get_db_connection():
    conn = sqlite3.connect('expense_tracker.db')
    conn.row_factory = sqlite3.Row
    return conn

# Context processor to make session available in templates
@app.context_processor
def inject_session():
    return dict(session=session)

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and verify_password(password, user['password_hash']):
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Validation
        if len(password) < 6:
            flash('Password must be at least 6 characters', 'error')
            return render_template('register.html')
        
        conn = get_db_connection()
        
        # Check if user already exists
        existing_user = conn.execute('SELECT * FROM users WHERE username = ? OR email = ?', (username, email)).fetchone()
        if existing_user:
            flash('Username or email already exists', 'error')
            conn.close()
            return render_template('register.html')
        
        # Create new user
        password_hash = hash_password(password)
        conn.execute('INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)', 
                    (username, email, password_hash))
        conn.commit()
        conn.close()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db_connection()
    
    # Get user's recent transactions
    transactions = conn.execute('''
        SELECT * FROM transactions 
        WHERE user_id = ? 
        ORDER BY date DESC 
        LIMIT 10
    ''', (session['user_id'],)).fetchall()
    
    # Calculate totals
    totals = conn.execute('''
        SELECT 
            COALESCE(SUM(CASE WHEN type = 'income' THEN amount ELSE 0 END), 0) as total_income,
            COALESCE(SUM(CASE WHEN type = 'expense' THEN amount ELSE 0 END), 0) as total_expenses
        FROM transactions 
        WHERE user_id = ?
    ''', (session['user_id'],)).fetchone()
    
    total_income = totals['total_income']
    total_expenses = totals['total_expenses']
    pending_amount = total_income - total_expenses
    
    # Get expense categories for chart
    expense_categories = conn.execute('''
        SELECT category, SUM(amount) as total
        FROM transactions 
        WHERE user_id = ? AND type = 'expense'
        GROUP BY category
    ''', (session['user_id'],)).fetchall()
    
    chart_data = {
        'categories': [cat['category'] for cat in expense_categories],
        'amounts': [float(cat['total']) for cat in expense_categories]
    }
    
    conn.close()
    
    return render_template('dashboard.html', 
                         transactions=transactions,
                         total_income=total_income,
                         total_expenses=total_expenses,
                         pending_amount=pending_amount,
                         chart_data=chart_data)

@app.route('/add_transaction', methods=['POST'])
@login_required
def add_transaction():
    try:
        transaction_type = request.form['type']
        category = request.form['category']
        amount = float(request.form['amount'])
        description = request.form.get('description', '')
        date_str = request.form['date']
        
        # Validation
        if amount <= 0:
            flash('Amount must be greater than 0', 'error')
        elif transaction_type not in ['income', 'expense']:
            flash('Invalid transaction type', 'error')
        else:
            conn = get_db_connection()
            conn.execute('''
                INSERT INTO transactions (user_id, type, category, amount, description, date)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (session['user_id'], transaction_type, category, amount, description, date_str))
            conn.commit()
            conn.close()
            flash('Transaction added successfully!', 'success')
    
    except ValueError:
        flash('Invalid amount or date format', 'error')
    except Exception as e:
        flash('An error occurred while adding the transaction', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/api/chart_data')
@login_required
def api_chart_data():
    conn = get_db_connection()
    expense_categories = conn.execute('''
        SELECT category, SUM(amount) as total
        FROM transactions 
        WHERE user_id = ? AND type = 'expense'
        GROUP BY category
    ''', (session['user_id'],)).fetchall()
    conn.close()
    
    chart_data = {
        'categories': [cat['category'] for cat in expense_categories],
        'amounts': [float(cat['total']) for cat in expense_categories]
    }
    
    return jsonify(chart_data)

@app.route('/download_excel')
@login_required
def download_excel():
    try:
        conn = get_db_connection()
        transactions = conn.execute('''
            SELECT * FROM transactions 
            WHERE user_id = ? 
            ORDER BY date DESC
        ''', (session['user_id'],)).fetchall()
        
        # Create CSV data
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow(['Date', 'Type', 'Category', 'Amount', 'Description'])
        
        total_income = 0
        total_expenses = 0
        
        # Write transaction data
        for t in transactions:
            writer.writerow([
                t['date'],
                t['type'].title(),
                t['category'],
                t['amount'],
                t['description'] or ''
            ])
            
            if t['type'] == 'income':
                total_income += t['amount']
            else:
                total_expenses += t['amount']
        
        # Add summary rows
        writer.writerow([])
        writer.writerow(['SUMMARY'])
        writer.writerow(['Total Income', '', '', total_income, ''])
        writer.writerow(['Total Expenses', '', '', total_expenses, ''])
        writer.writerow(['Net Amount', '', '', total_income - total_expenses, ''])
        
        conn.close()
        
        # Convert to bytes
        output.seek(0)
        csv_data = output.getvalue()
        output.close()
        
        return send_file(
            io.BytesIO(csv_data.encode('utf-8')),
            download_name=f'expense_report_{datetime.now().strftime("%Y%m%d")}.csv',
            as_attachment=True,
            mimetype='text/csv'
        )
    
    except Exception as e:
        flash('Error generating CSV file', 'error')
        return redirect(url_for('dashboard'))

@app.route('/logout')
@login_required
def logout():
    session.clear()
    return redirect(url_for('login'))

# Initialize database on startup
init_db()

if __name__ == '__main__':
    app.run(debug=True)
