# Login & Registration System

A desktop application built with Python and Tkinter demonstrating fundamental concepts in GUI development, database integration, and user authentication.

## 📸 Screenshots

### Login Screen
![Login Screen](screenshots/login.png)

### Registration Screen
![Registration Screen](screenshots/register.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

*Screenshots show the application running with MySQL backend*

## ✨ Features

- ✅ User registration with email and username validation
- ✅ Password hashing using SHA-256
- ✅ Login authentication against MySQL database
- ✅ Form validation (email format, password length, username requirements)
- ✅ User dashboard after successful login
- ✅ Clean, functional GUI using Tkinter
- ✅ Exception handling for database errors and validation failures

## 🛠️ Technologies Used

- **Language:** Python 3.x
- **GUI Framework:** Tkinter (built-in)
- **Database:** MySQL
- **Database Connector:** mysql-connector-python
- **Password Hashing:** hashlib (SHA-256)
- **Validation:** Regular expressions (re module)

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- MySQL server (XAMPP, MySQL Workbench, or standalone MySQL)
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/login-registration-system.git
cd login-registration-system
```

### Step 2: Install Dependencies
```bash
pip install mysql-connector-python
```

### Step 3: Setup MySQL Database

Start your MySQL server and create the database:

```sql
CREATE DATABASE IF NOT EXISTS user_system_db;

USE user_system_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Step 4: Configure Database Connection

Open `login_system.py` and update these settings to match your MySQL configuration:

```python
self.host = "localhost"
self.port = 3308  # Change to your MySQL port (default is 3306)
self.user = "root"  # Change to your MySQL username
self.password = ""  # Change to your MySQL password
```

### Step 5: Run the Application
```bash
python login_system.py
```

## 💻 Usage

1. **Register a New Account:**
   - Click "Register here" on the login screen
   - Fill in username (3-20 characters, alphanumeric)
   - Enter valid email address
   - Create password (minimum 6 characters)
   - Confirm password
   - Click "REGISTER"

2. **Login:**
   - Enter your registered username
   - Enter your password
   - Click "LOGIN"

3. **Dashboard:**
   - View welcome message
   - Click "LOGOUT" to return to login screen

## 📚 Key Concepts Demonstrated

This project demonstrates the following programming concepts:

1. **Object-Oriented Programming** - DatabaseConnection class, User class with static methods
2. **Functions & Validation** - Reusable validation functions for email, username, and password
3. **Exception Handling** - Try-catch blocks for MySQL errors and authentication failures
4. **GUI Event Programming** - Tkinter widgets and event handlers
5. **Database Integration** - CRUD operations (Create users, Read for authentication)
6. **Security Basics** - Password hashing and input validation

## ⚠️ Known Limitations & Security Concerns

Being transparent about what this project lacks:

### Security Issues
- **SHA-256 is not sufficient** for password hashing in production environments. Industry standard is bcrypt or Argon2
- **No salt** is added to password hashes, making it vulnerable to rainbow table attacks
- **No rate limiting** on login attempts (vulnerable to brute force attacks)
- **Database credentials hardcoded** in source code - should use environment variables
- **No session management** or timeout functionality
- **No two-factor authentication** support

### Functional Limitations
- No password reset/recovery feature
- No email verification
- No user profile editing
- No account deletion functionality
- No admin panel or user management
- No audit logging of user actions

### Code Quality
- No unit tests or integration tests
- Limited error logging (using print statements)
- No configuration file - settings hardcoded
- Tightly coupled components (could benefit from better separation of concerns)

### Deployment
- Requires local MySQL installation (not cloud-ready)
- No Docker containerization
- No CI/CD pipeline
- Not web-accessible (desktop-only)

## 🔧 What Production-Ready Would Look Like

If this were built for real-world use, here's what would change:

1. **Security:**
   - Use `bcrypt` or `Argon2` for password hashing with proper salting
   - Implement rate limiting for login attempts (e.g., max 5 attempts per hour)
   - Add email verification during registration
   - Store credentials in environment variables or secure vaults
   - Implement session tokens (JWT) with expiration
   - Add input sanitization beyond basic validation

2. **Architecture:**
   - Separate UI, business logic, and data access layers
   - Use SQLAlchemy ORM instead of raw SQL
   - Implement repository pattern for database operations
   - Add dependency injection for better testability

3. **Testing:**
   - Write unit tests with pytest (>80% code coverage)
   - Add integration tests for database operations
   - Implement end-to-end testing
   - Set up continuous integration

4. **Modern Stack:**
   - Convert to web application using Flask or FastAPI
   - Use PostgreSQL or MongoDB for better scalability
   - Create REST API with proper authentication endpoints
   - Build modern frontend with React or Vue.js
   - Implement OAuth2 for third-party authentication

5. **DevOps:**
   - Containerize with Docker
   - Set up CI/CD pipeline (GitHub Actions)
   - Deploy to cloud platform (AWS, Heroku, DigitalOcean)
   - Add monitoring and logging (Sentry, CloudWatch)
   - Implement database backups and disaster recovery

## 🎯 Potential Improvements

Realistic enhancements that could be added:

- [ ] Add password strength indicator on registration form
- [ ] Implement "Show/Hide Password" toggle
- [ ] Create user profile page with editable information
- [ ] Add account deletion feature with confirmation
- [ ] Implement "Remember Me" functionality
- [ ] Add password change feature
- [ ] Create better error messages with suggestions
- [ ] Add loading indicators for database operations
- [ ] Improve UI/UX with modern styling
- [ ] Export user data functionality
- [ ] Dark mode toggle

## 📁 Project Structure

```
login-registration-system/
├── README.md                 # Project documentation
├── login_system.py          # Main application file
├── requirements.txt         # Python dependencies
├── screenshots/             # Application screenshots
│   ├── login.png
│   ├── register.png
│   └── dashboard.png
├── .gitignore              # Git ignore file
└── LICENSE                 # MIT License
```

## 💬 Feedback

This is a personal project built for learning and portfolio purposes. While I'm not accepting contributions, I'm always open to feedback and suggestions. Feel free to open an issue if you spot any bugs or have ideas for improvement.

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**[Emilio Justine V. Avio]**  
Email: emilioavio17@gmail.com  
GitHub: (https://github.com/Jazten56)  
LinkedIn: (www.linkedin.com/in/emilioavio)

---

## 📌 About This Project

This project demonstrates fundamental Python programming concepts including GUI development, database integration, and basic authentication flows. While functional, it's built with a learning mindset and intentionally kept simple to focus on core concepts.

I recognize the security limitations and architectural simplifications made here. My ongoing learning focuses on modern web frameworks, advanced security practices, cloud deployment, and professional software development methodologies.

I value honest assessment and constructive feedback as part of continuous improvement.

---

*Built with Python, Tkinter, and MySQL*  
*Last Updated: January 2026*