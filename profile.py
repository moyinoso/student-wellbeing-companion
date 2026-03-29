import tkinter as tk

class ProfilePage:
    def __init__(self, root, user_data, back_callback):
        self.root = root
        self.user_data = user_data
        self.back_callback = back_callback
        self.build_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def build_page(self):
        self.clear_window()

        self.root.title("Profile - Student Wellbeing Companion")
        self.root.geometry("800x500")
        self.root.configure(bg="#EAF6F6")

        user_id, full_name, email, username = self.user_data

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        title_label = tk.Label(
            main_frame,
            text="User Profile",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(20, 20))

        info_frame = tk.Frame(main_frame, bg="white", padx=30, pady=30)
        info_frame.pack(pady=20)

        tk.Label(info_frame, text="Full Name:", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0, sticky="w", pady=10)
        tk.Label(info_frame, text=full_name, font=("Arial", 12), bg="white").grid(row=0, column=1, pady=10)

        tk.Label(info_frame, text="Email:", font=("Arial", 12, "bold"), bg="white").grid(row=1, column=0, sticky="w", pady=10)
        tk.Label(info_frame, text=email, font=("Arial", 12), bg="white").grid(row=1, column=1, pady=10)

        tk.Label(info_frame, text="Username:", font=("Arial", 12, "bold"), bg="white").grid(row=2, column=0, sticky="w", pady=10)
        tk.Label(info_frame, text=username, font=("Arial", 12), bg="white").grid(row=2, column=1, pady=10)

        back_button = tk.Button(
            main_frame,
            text="Back to Dashboard",
            font=("Arial", 11, "bold"),
            bg="#6C757D",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.back_callback
        )
        back_button.pack(pady=20)