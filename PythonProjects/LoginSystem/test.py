# Test Python
print("Python is working!")

# Test tkinter
import tkinter as tk
root = tk.Tk()
root.title("Test")
tk.Label(root, text="Tkinter works!").pack()
print("Tkinter is working!")
root.destroy()

# Test MySQL connector
import mysql.connector
print("MySQL connector is installed!")

print("\n✓ All components are ready!")