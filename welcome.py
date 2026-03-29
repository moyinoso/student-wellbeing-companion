import tkinter as tk
from tkinter import messagebox
from utils import get_motivation_quote
from auth import register_user, login_user
# It means the Sign Up form can now use the real registration logic from auth.py
from dashboard import DashboardPage


class WelcomePage:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Wellbeing Companion")
        self.root.geometry("800x500")
        self.root.configure(bg="#EAF6F6")
        self.root.resizable(False, False)

        self.build_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
            # before opening a new page, the program clears the old page

    def build_page(self):
        self.clear_window()
        # whenever we want to show the Welcome page again, 
        # we first remove all current widgets, then rebuild the page cleanly

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True)

        title_label = tk.Label(
            main_frame,
            text="Student Wellbeing Companion",
            font=("Arial", 24, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(40, 10))

        subtitle_label = tk.Label(
            main_frame,
            text="Track your daily wellbeing and receive supportive recommendations.",
            font=("Arial", 12),
            bg="#EAF6F6",
            fg="#355C7D"
        )
        subtitle_label.pack(pady=(0, 20))

        quote_label = tk.Label(
            main_frame,
            text=get_motivation_quote(),
            font=("Arial", 11, "italic"),
            bg="#EAF6F6",
            fg="#4F6D7A",
            wraplength=500,
            justify="center"
        )
        quote_label.pack(pady=(0, 30))

        button_frame = tk.Frame(main_frame, bg="#EAF6F6")
        button_frame.pack(pady=20)

        signup_button = tk.Button(
            button_frame,
            text="Sign Up",
            font=("Arial", 12, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.open_signup
        )
        signup_button.pack(pady=10)

        signin_button = tk.Button(
            button_frame,
            text="Sign In",
            font=("Arial", 12, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.open_signin
        )
        signin_button.pack(pady=10)

        exit_button = tk.Button(
            button_frame,
            text="Exit",
            font=("Arial", 12, "bold"),
            bg="#D9534F",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.root.destroy
        )
        exit_button.pack(pady=10)

    def open_signup(self):
        self.clear_window()

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True)

        title_label = tk.Label(
            main_frame,
            text="Create Account",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(20, 20))

        form_frame = tk.Frame(main_frame, bg="white", padx=30, pady=30)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Full Name", font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=8)
        self.full_name_entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
        self.full_name_entry.grid(row=0, column=1, pady=8)

        tk.Label(form_frame, text="Email", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=8)
        self.email_entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
        self.email_entry.grid(row=1, column=1, pady=8)

        tk.Label(form_frame, text="Username", font=("Arial", 11), bg="white").grid(row=2, column=0, sticky="w", pady=8)
        self.username_entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
        self.username_entry.grid(row=2, column=1, pady=8)

        tk.Label(form_frame, text="Password", font=("Arial", 11), bg="white").grid(row=3, column=0, sticky="w", pady=8)
        self.password_entry = tk.Entry(form_frame, font=("Arial", 11), width=30, show="*")
        # This hides the typed password on the screen.
        self.password_entry.grid(row=3, column=1, pady=8)

        button_frame = tk.Frame(main_frame, bg="#EAF6F6")
        button_frame.pack(pady=20)

        create_button = tk.Button(
            button_frame,
            text="Create Account",
            font=("Arial", 12, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.submit_signup
            # That means when clicked, it will call the method submit_signup().
        )
        create_button.grid(row=0, column=0, padx=10)

        back_button = tk.Button(
            button_frame,
            text="Back",
            font=("Arial", 12, "bold"),
            bg="#6C757D",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.build_page
            # returns the user to the Welcome page.
        )
        back_button.grid(row=0, column=1, padx=10)

    def submit_signup(self):
        full_name = self.full_name_entry.get().strip()
        email = self.email_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        # .get() It reads text from the entry box.
        # . strip() removes extra spaces before and after the text.

        if not full_name or not email or not username or not password:
            messagebox.showerror("Input Error", "All fields are required.")
            return
        # checks that every field has something inside it.

        success, message = register_user(full_name, email, username, password)
        # This line is the connection between GUI and backend logic: sends the form data to auth.py

        if success:
            messagebox.showinfo("Success", message)
            self.build_page()
        else:
            messagebox.showerror("Registration Error", message)

    def open_signin(self):
        self.clear_window()

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True)

        title_label = tk.Label(
            main_frame,
            text="Sign In",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(30, 20))

        form_frame = tk.Frame(main_frame, bg="white", padx=30, pady=30)
        form_frame.pack(pady=20)

        tk.Label(form_frame, text="Username", font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=10)
        self.signin_username_entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
        self.signin_username_entry.grid(row=0, column=1, pady=10)

        tk.Label(form_frame, text="Password", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=10)
        self.signin_password_entry = tk.Entry(form_frame, font=("Arial", 11), width=30, show="*")
        self.signin_password_entry.grid(row=1, column=1, pady=10)

        button_frame = tk.Frame(main_frame, bg="#EAF6F6")
        button_frame.pack(pady=20)

        login_button = tk.Button(
            button_frame,
            text="Login",
            font=("Arial", 12, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.submit_signin
        )
        login_button.grid(row=0, column=0, padx=10)

        back_button = tk.Button(
            button_frame,
            text="Back",
            font=("Arial", 12, "bold"),
            bg="#6C757D",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.build_page
        )
        back_button.grid(row=0, column=1, padx=10)

# self.signin_username_entry and self.signin_password_entry: 
# These store the entry widgets so the next method can read what the user typed.

    def submit_signin(self):
        # This method does the real login work.
        username = self.signin_username_entry.get().strip()
        password = self.signin_password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Input Error", "Username and password are required.")
            return

        success, result = login_user(username, password)

        if success:
            messagebox.showinfo("Success", "Login successful.")
            DashboardPage(self.root, result)
        else:
            messagebox.showerror("Login Error", result)