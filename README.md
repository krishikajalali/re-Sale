# Re:Sale - College Marketplace

A web-based marketplace platform designed specifically for college students to buy and sell academic items like books, lab coats, electronics, and other essentials within their college community.

## 🎯 Project Overview

Re:Sale is a secure, college-focused e-commerce platform that enables students to:
- List items for sale with detailed descriptions and images
- Browse and search for products from fellow students
- Contact sellers directly via email or WhatsApp
- Receive notifications when someone shows interest in their items
- Manage their profile and listed products

## ✨ Features

### 🔐 **Authentication & Security**
- Secure user registration with college email verification
- Password hashing using Werkzeug security
- Session management with Flask-Login
- College-specific user validation

### 🛍️ **Product Management**
- List products with title, description, category, price, and condition
- Image upload functionality for product photos
- Product categorization (Books, Lab Coats, Electronics, Stationery, Instruments, Other)
- Mark products as sold/available
- Edit and manage listed items

### 💬 **Communication Features**
- Direct email contact with sellers
- WhatsApp integration for instant messaging
- In-app notification system
- Interest notifications sent to sellers
- Pre-filled contact messages with product details

### 🔔 **Notification System**
- Real-time notification badge in navbar
- Comprehensive notifications page
- Mark notifications as read/unread
- Email and WhatsApp links in notifications
- Automatic notification count updates

### 🎨 **User Interface**
- Modern, responsive Bootstrap-based design
- Mobile-friendly interface
- Gradient color schemes and smooth animations
- Intuitive navigation and user experience
- Product filtering and sorting options

### 👤 **User Profile Management**
- Complete user profiles with contact information
- View personal listed items
- Edit profile information
- Track selling history

## 🛠️ Technology Stack

### **Frontend**
- HTML5 with Jinja2 templating
- CSS3 with custom styling
- Bootstrap 5.3.0 for responsive design
- JavaScript for interactive features
- Bootstrap Icons for UI elements

### **Backend**
- Python 3.x
- Flask web framework
- Flask-SQLAlchemy for database ORM
- Flask-Login for authentication
- Werkzeug for security and file handling

### **Database**
- SQLite database
- Three main tables: Students, Products, Notifications
- Foreign key relationships for data integrity

## 📋 Prerequisites

Before setting up the project, ensure you have:
- Python 3.7 or higher installed
- pip (Python package installer)
- Git (for cloning the repository)

## 🚀 Setup Instructions

### 1. **Clone the Repository**
```bash
git clone <repository-url>
cd re-sale
```

### 2. **Create Project Structure** (if not cloned)
```bash
mkdir re-sale
cd re-sale
mkdir -p templates/components static/{css,js,images/products}
```

### 3. **Install Dependencies**
```bash
pip3 install -r requirements.txt
```

**Required packages:**
- Flask==2.3.3
- Flask-SQLAlchemy==3.0.5
- Flask-Login==0.6.3
- Werkzeug==2.3.7

### 4. **Set Up Environment Variables** (Optional)
Create a `.env` file for production:
```bash
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///database.db
```

### 5. **Initialize Database**
The database will be automatically created when you first run the application.

## 🏃‍♂️ Running the Application

### **Development Mode**
```bash
# Navigate to project directory
cd /path/to/re-sale

# Run the Flask application
python3 app.py
```

### **Alternative Running Methods**
```bash
# Using Flask command
export FLASK_APP=app.py
export FLASK_ENV=development
flask run

# Or with specific host and port
python3 app.py --host=0.0.0.0 --port=5000
```

### **Access the Application**
- Open your web browser
- Navigate to: `http://localhost:5000`
- The application will be running on port 5000 by default

## 📁 Project Structure

```
re-sale/
├── app.py                          # Main Flask application
├── models.py                       # Database models
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── database.db                     # SQLite database (auto-generated)
├── templates/                      # HTML templates
│   ├── base.html                   # Base template
│   ├── index.html                  # Home page
│   ├── login.html                  # Login page
│   ├── register.html               # Registration page
│   ├── profile.html                # User profile
│   ├── add_product.html            # Add product form
│   ├── notifications.html          # Notifications page
│   └── components/
│       ├── navbar.html             # Navigation bar
│       └── footer.html             # Footer component
└── static/                         # Static files
    ├── css/
    │   └── style.css               # Custom styles
    ├── js/                         # JavaScript files
    └── images/
        └── products/               # Product images storage
```

## 🗄️ Database Schema

### **Students Table**
- `student_id` (Primary Key)
- `roll_no` (Student roll number)
- `name` (Full name)
- `email` (College email - unique)
- `phone_number` (WhatsApp number)
- `password` (Hashed password)
- `course` (Academic course)
- `year` (Current year/semester)
- `department` (Academic department)
- `created_at` (Registration timestamp)

### **Products Table**
- `product_id` (Primary Key)
- `student_id` (Foreign Key → Students)
- `title` (Product name)
- `description` (Product description)
- `category` (Product category)
- `price` (Product price)
- `condition` (Product condition)
- `image_path` (Product image path)
- `is_sold` (Availability status)
- `created_at` (Listing timestamp)
- `updated_at` (Last update timestamp)

### **Notifications Table**
- `notification_id` (Primary Key)
- `sender_id` (Foreign Key → Students)
- `recipient_id` (Foreign Key → Students)
- `product_id` (Foreign Key → Products)
- `message` (Notification message)
- `is_read` (Read status)
- `created_at` (Notification timestamp)

## 🔧 Configuration

### **Application Settings**
- **Secret Key**: Change the secret key in `app.py` for production
- **Database**: SQLite database stored as `database.db`
- **Upload Folder**: Product images stored in `static/images/products/`
- **Debug Mode**: Enabled by default (disable for production)

### **Security Considerations**
- Passwords are hashed using Werkzeug security
- File uploads are secured with filename validation
- CSRF protection through Flask-WTF (can be added)
- College email validation during registration

## 🚀 Deployment

### **For Production Deployment:**

1. **Update Configuration**
```python
app.config['SECRET_KEY'] = 'your-production-secret-key'
app.config['DEBUG'] = False
```

2. **Use Production WSGI Server**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

3. **Set Up Reverse Proxy** (Nginx recommended)

4. **Configure Environment Variables**

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📝 API Endpoints

### **Authentication**
- `GET /` - Home page with product listings
- `GET /login` - Login page
- `POST /login` - Process login
- `GET /register` - Registration page
- `POST /register` - Process registration
- `GET /logout` - Logout user

### **Products**
- `GET /add_product` - Add product form
- `POST /add_product` - Create new product
- `GET /profile` - User profile and products

### **Notifications**
- `GET /notifications` - View notifications
- `POST /send_notification` - Send notification
- `GET /mark_notification_read/<id>` - Mark as read
- `GET /mark_all_notifications_read` - Mark all as read
- `GET /get_notification_count` - Get unread count

## 🐛 Troubleshooting

### **Common Issues:**

1. **Database not found**
   - Ensure the app runs once to create the database
   - Check file permissions in the project directory

2. **Import errors**
   - Verify all dependencies are installed: `pip3 install -r requirements.txt`
   - Check Python version compatibility

3. **Image upload issues**
   - Ensure `static/images/products/` directory exists
   - Check file permissions for the upload directory

4. **Port already in use**
   - Change the port in `app.py`: `app.run(port=5001)`
   - Or kill the process using the port

## 📞 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the troubleshooting section above

## 📄 License

This project is developed for educational purposes. Please ensure compliance with your institution's policies when deploying.

---

**Happy Selling! 🛍️**
