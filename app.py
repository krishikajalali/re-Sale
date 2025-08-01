from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'  # Change this in production
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/images/products'

# Initialize extensions
from models import db, Student, Product, Notification
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return Student.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    products = Product.query.filter_by(is_sold=False).all()
    return render_template('index.html', products=products)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        student = Student.query.filter_by(email=email).first()
        
        if student and check_password_hash(student.password, password):
            login_user(student)
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone_number = request.form['phone_number']
        password = request.form['password']
        roll_no = request.form['roll_no']
        course = request.form['course']
        year = request.form['year']
        department = request.form['department']
        
        # Check if user already exists
        if Student.query.filter_by(email=email).first():
            flash('Email already registered')
            return redirect(url_for('register'))
        
        # Create new student
        hashed_password = generate_password_hash(password)
        new_student = Student(
            name=name,
            email=email,
            phone_number=phone_number,
            password=hashed_password,
            roll_no=roll_no,
            course=course,
            year=year,
            department=department
        )
        
        db.session.add(new_student)
        db.session.commit()
        
        flash('Registration successful')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/profile')
@login_required
def profile():
    user_products = Product.query.filter_by(student_id=current_user.student_id).all()
    return render_template('profile.html', products=user_products)

@app.route('/add_product', methods=['GET', 'POST'])
@login_required
def add_product():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        category = request.form['category']
        price = float(request.form['price'])
        condition = request.form['condition']
        
        # Handle image upload
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file.filename != '':
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                image_path = f'images/products/{filename}'
        
        new_product = Product(
            student_id=current_user.student_id,
            title=title,
            description=description,
            category=category,
            price=price,
            condition=condition,
            image_path=image_path
        )
        
        db.session.add(new_product)
        db.session.commit()
        
        flash('Product listed successfully!')
        return redirect(url_for('index'))
    
    return render_template('add_product.html')

# Notification routes
@app.route('/send_notification', methods=['POST'])
@login_required
def send_notification():
    data = request.get_json()
    recipient_id = data.get('recipient_id')
    product_id = data.get('product_id')
    message = data.get('message')
    
    if not recipient_id or not message:
        return jsonify({'success': False, 'error': 'Missing required fields'})
    
    # Don't send notification to yourself
    if int(recipient_id) == current_user.student_id:
        return jsonify({'success': False, 'error': 'Cannot send notification to yourself'})
    
    # Create notification
    notification = Notification(
        sender_id=current_user.student_id,
        recipient_id=recipient_id,
        product_id=product_id,
        message=message
    )
    
    db.session.add(notification)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Notification sent successfully'})

@app.route('/notifications')
@login_required
def notifications():
    user_notifications = Notification.query.filter_by(recipient_id=current_user.student_id).order_by(Notification.created_at.desc()).all()
    return render_template('notifications.html', notifications=user_notifications)

@app.route('/mark_notification_read/<int:notification_id>')
@login_required
def mark_notification_read(notification_id):
    notification = Notification.query.get_or_404(notification_id)
    
    # Check if the notification belongs to the current user
    if notification.recipient_id != current_user.student_id:
        flash('Access denied')
        return redirect(url_for('notifications'))
    
    notification.is_read = True
    db.session.commit()
    
    return redirect(url_for('notifications'))

@app.route('/mark_all_notifications_read')
@login_required
def mark_all_notifications_read():
    notifications = Notification.query.filter_by(recipient_id=current_user.student_id, is_read=False).all()
    
    for notification in notifications:
        notification.is_read = True
    
    db.session.commit()
    
    return redirect(url_for('notifications'))

@app.route('/get_notification_count')
@login_required
def get_notification_count():
    count = current_user.get_unread_notifications_count()
    return jsonify({'count': count})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
