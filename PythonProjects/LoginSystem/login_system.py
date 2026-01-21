"""
Academic Login and Registration System
Using: tkinter (GUI), MySQL (Database), hashlib (Password Hashing)
Demonstrates: Functions, OOP, Exception Handling, GUI Events
XAMPP Configuration: Port 3308
"""

import tkinter as tk
from tkinter import messagebox
import mysql.connector
from mysql.connector import Error
import hashlib
import re


# ==================== DATABASE CONNECTION CLASS ====================
class DatabaseConnection:
    """Handles all database operations"""
    
    def __init__(self):
        """Initialize database connection parameters"""
        self.host = "localhost"
        self.port = 3308  # XAMPP MySQL port
        self.user = "root"  # XAMPP default username
        self.password = ""  # XAMPP default: no password
        self.database = "user_system_db"
    
    def create_connection(self):
        """Create and return database connection"""
        try:
            connection = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password
            )
            return connection
        except Error as e:
            messagebox.showerror("Database Error", f"Error connecting to MySQL: {e}")
            return None
    
    def initialize_database(self):
        """Create database and users table if they don't exist"""
        connection = self.create_connection()
        if connection:
            try:
                cursor = connection.cursor()
                
                # Use existing database
                cursor.execute(f"USE {self.database}")
                
                print("✓ Database connected successfully!")
                
            except Error as e:
                messagebox.showerror("Database Error", f"Error initializing database: {e}")
            finally:
                cursor.close()
                connection.close()
    
    def get_database_connection(self):
        """Get connection to the application database"""
        try:
            connection = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database
            )
            return connection
        except Error as e:
            messagebox.showerror("Database Error", f"Error connecting to database: {e}")
            return None


# ==================== USER CLASS (OOP) ====================
class User:
    """Represents a user in the system"""
    
    def __init__(self, username, email, password):
        """Initialize user object"""
        self.username = username
        self.email = email
        self.password = password
    
    @staticmethod
    def hash_password(password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register(self, db_connection):
        """Register new user in database"""
        try:
            cursor = db_connection.cursor()
            hashed_pw = self.hash_password(self.password)
            
            insert_query = """
            INSERT INTO users (username, email, password) 
            VALUES (%s, %s, %s)
            """
            cursor.execute(insert_query, (self.username, self.email, hashed_pw))
            db_connection.commit()
            cursor.close()
            return True
            
        except mysql.connector.IntegrityError:
            raise Exception("Username or email already exists!")
        except Error as e:
            raise Exception(f"Registration failed: {e}")
    
    @staticmethod
    def authenticate(username, password, db_connection):
        """Authenticate user login"""
        try:
            cursor = db_connection.cursor()
            hashed_pw = User.hash_password(password)
            
            select_query = """
            SELECT * FROM users 
            WHERE username = %s AND password = %s
            """
            cursor.execute(select_query, (username, hashed_pw))
            result = cursor.fetchone()
            cursor.close()
            
            if result:
                return True
            else:
                raise Exception("Invalid username or password!")
                
        except Error as e:
            raise Exception(f"Authentication error: {e}")


# ==================== VALIDATION FUNCTIONS ====================
def validate_email(email):
    """Validate email format using regex"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_username(username):
    """Validate username (3-20 characters, alphanumeric and underscore only)"""
    if len(username) < 3 or len(username) > 20:
        return False
    return username.isalnum() or '_' in username


def validate_password(password):
    """Validate password strength (minimum 6 characters)"""
    return len(password) >= 6


# ==================== GUI APPLICATION CLASS ====================
class LoginRegistrationApp:
    """Main application class for Login/Registration GUI"""
    
    def __init__(self, root):
        """Initialize the application"""
        self.root = root
        self.root.title("Login & Registration System")
        self.root.geometry("450x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#ecf0f1")
        
        # Initialize database
        self.db = DatabaseConnection()
        self.db.initialize_database()
        
        # Show login screen by default
        self.show_login_screen()
    
    def clear_screen(self):
        """Clear all widgets from the window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    # ==================== LOGIN SCREEN ====================
    def show_login_screen(self):
        """Display login screen"""
        self.clear_screen()
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(expand=True)
        
        # Title
        title_label = tk.Label(
            main_frame, 
            text="LOGIN", 
            font=("Arial", 28, "bold"),
            fg="#2c3e50",
            bg="#ecf0f1"
        )
        title_label.pack(pady=30)
        
        # Input frame
        input_frame = tk.Frame(main_frame, bg="#ecf0f1")
        input_frame.pack(pady=20)
        
        # Username
        tk.Label(
            input_frame, 
            text="Username:", 
            font=("Arial", 12),
            bg="#ecf0f1"
        ).grid(row=0, column=0, sticky="w", pady=15, padx=10)
        
        self.login_username = tk.Entry(
            input_frame, 
            font=("Arial", 12), 
            width=25,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.login_username.grid(row=0, column=1, pady=15)
        
        # Password
        tk.Label(
            input_frame, 
            text="Password:", 
            font=("Arial", 12),
            bg="#ecf0f1"
        ).grid(row=1, column=0, sticky="w", pady=15, padx=10)
        
        self.login_password = tk.Entry(
            input_frame, 
            font=("Arial", 12), 
            width=25, 
            show="●",
            relief=tk.SOLID,
            borderwidth=1
        )
        self.login_password.grid(row=1, column=1, pady=15)
        
        # Login button
        login_btn = tk.Button(
            main_frame,
            text="LOGIN",
            font=("Arial", 13, "bold"),
            bg="#27ae60",
            fg="white",
            width=25,
            height=2,
            cursor="hand2",
            relief=tk.FLAT,
            command=self.handle_login
        )
        login_btn.pack(pady=25)
        
        # Register link
        register_label = tk.Label(
            main_frame,
            text="Don't have an account? Register here",
            font=("Arial", 10, "underline"),
            fg="#3498db",
            bg="#ecf0f1",
            cursor="hand2"
        )
        register_label.pack(pady=10)
        register_label.bind("<Button-1>", lambda e: self.show_register_screen())
    
    def handle_login(self):
        """Handle login button click event"""
        username = self.login_username.get().strip()
        password = self.login_password.get()
        
        if not username or not password:
            messagebox.showwarning("Input Error", "Please fill in all fields!")
            return
        
        try:
            connection = self.db.get_database_connection()
            if connection:
                if User.authenticate(username, password, connection):
                    messagebox.showinfo("Success", f"Welcome back, {username}!")
                    self.show_dashboard(username)
                connection.close()
        except Exception as e:
            messagebox.showerror("Login Failed", str(e))
    
    # ==================== REGISTRATION SCREEN ====================
    def show_register_screen(self):
        """Display registration screen"""
        self.clear_screen()
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(expand=True)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="REGISTER",
            font=("Arial", 28, "bold"),
            fg="#2c3e50",
            bg="#ecf0f1"
        )
        title_label.pack(pady=30)
        
        # Input frame
        input_frame = tk.Frame(main_frame, bg="#ecf0f1")
        input_frame.pack(pady=10)
        
        # Username
        tk.Label(
            input_frame, 
            text="Username:", 
            font=("Arial", 11),
            bg="#ecf0f1"
        ).grid(row=0, column=0, sticky="w", pady=12, padx=10)
        
        self.reg_username = tk.Entry(
            input_frame, 
            font=("Arial", 11), 
            width=25,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.reg_username.grid(row=0, column=1, pady=12)
        
        # Email
        tk.Label(
            input_frame, 
            text="Email:", 
            font=("Arial", 11),
            bg="#ecf0f1"
        ).grid(row=1, column=0, sticky="w", pady=12, padx=10)
        
        self.reg_email = tk.Entry(
            input_frame, 
            font=("Arial", 11), 
            width=25,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.reg_email.grid(row=1, column=1, pady=12)
        
        # Password
        tk.Label(
            input_frame, 
            text="Password:", 
            font=("Arial", 11),
            bg="#ecf0f1"
        ).grid(row=2, column=0, sticky="w", pady=12, padx=10)
        
        self.reg_password = tk.Entry(
            input_frame, 
            font=("Arial", 11), 
            width=25, 
            show="●",
            relief=tk.SOLID,
            borderwidth=1
        )
        self.reg_password.grid(row=2, column=1, pady=12)
        
        # Confirm Password
        tk.Label(
            input_frame, 
            text="Confirm Password:", 
            font=("Arial", 11),
            bg="#ecf0f1"
        ).grid(row=3, column=0, sticky="w", pady=12, padx=10)
        
        self.reg_confirm_password = tk.Entry(
            input_frame, 
            font=("Arial", 11), 
            width=25, 
            show="●",
            relief=tk.SOLID,
            borderwidth=1
        )
        self.reg_confirm_password.grid(row=3, column=1, pady=12)
        
        # Register button
        register_btn = tk.Button(
            main_frame,
            text="REGISTER",
            font=("Arial", 13, "bold"),
            bg="#3498db",
            fg="white",
            width=25,
            height=2,
            cursor="hand2",
            relief=tk.FLAT,
            command=self.handle_registration
        )
        register_btn.pack(pady=20)
        
        # Back to login link
        login_label = tk.Label(
            main_frame,
            text="Already have an account? Login here",
            font=("Arial", 10, "underline"),
            fg="#27ae60",
            bg="#ecf0f1",
            cursor="hand2"
        )
        login_label.pack(pady=10)
        login_label.bind("<Button-1>", lambda e: self.show_login_screen())
    
    def handle_registration(self):
        """Handle registration button click event"""
        username = self.reg_username.get().strip()
        email = self.reg_email.get().strip()
        password = self.reg_password.get()
        confirm_password = self.reg_confirm_password.get()
        
        # Validation
        if not username or not email or not password or not confirm_password:
            messagebox.showwarning("Input Error", "Please fill in all fields!")
            return
        
        if not validate_username(username):
            messagebox.showwarning("Validation Error", "Username must be 3-20 characters (alphanumeric)!")
            return
        
        if not validate_email(email):
            messagebox.showwarning("Validation Error", "Please enter a valid email address!")
            return
        
        if not validate_password(password):
            messagebox.showwarning("Validation Error", "Password must be at least 6 characters!")
            return
        
        if password != confirm_password:
            messagebox.showwarning("Validation Error", "Passwords do not match!")
            return
        
        # Registration
        try:
            connection = self.db.get_database_connection()
            if connection:
                user = User(username, email, password)
                if user.register(connection):
                    messagebox.showinfo("Success", "Registration successful! Please login.")
                    self.show_login_screen()
                connection.close()
        except Exception as e:
            messagebox.showerror("Registration Failed", str(e))
    
    # ==================== DASHBOARD SCREEN ====================
    def show_dashboard(self, username):
        """Display user dashboard after successful login"""
        self.clear_screen()
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(expand=True)
        
        # Welcome message
        welcome_label = tk.Label(
            main_frame,
            text=f"Welcome, {username}!",
            font=("Arial", 26, "bold"),
            fg="#27ae60",
            bg="#ecf0f1"
        )
        welcome_label.pack(pady=60)
        
        # Success message
        info_label = tk.Label(
            main_frame,
            text="You have successfully logged in!",
            font=("Arial", 14),
            fg="#2c3e50",
            bg="#ecf0f1"
        )
        info_label.pack(pady=20)
        
        # User info
        user_info = tk.Label(
            main_frame,
            text=f"Username: {username}",
            font=("Arial", 12),
            fg="#34495e",
            bg="#ecf0f1"
        )
        user_info.pack(pady=10)
        
        # Logout button
        logout_btn = tk.Button(
            main_frame,
            text="LOGOUT",
            font=("Arial", 13, "bold"),
            bg="#e74c3c",
            fg="white",
            width=20,
            height=2,
            cursor="hand2",
            relief=tk.FLAT,
            command=self.show_login_screen
        )
        logout_btn.pack(pady=40)


# ==================== MAIN PROGRAM ====================
if __name__ == "__main__":
    """Entry point of the application"""
    root = tk.Tk()
    app = LoginRegistrationApp(root)
    root.mainloop()