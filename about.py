import tkinter as tk


class AboutPage:
    def __init__(self, root, back_callback):
        self.root = root
        self.back_callback = back_callback
        self.build_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def build_page(self):
        self.clear_window()

        self.root.title("About - Student Wellbeing Companion")
        self.root.geometry("800x500")
        self.root.configure(bg="#EAF6F6")

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        title_label = tk.Label(
            main_frame,
            text="About This Application",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(20, 20))

        about_text = (
            "The Student Wellbeing Companion is designed to help students monitor their daily wellbeing.\n\n"
            "Users can record their mood, stress levels, sleep hours, and energy levels. "
            "The system analyzes this data and provides supportive recommendations.\n\n"
            "DISCLAIMER:\n"
            "This application does NOT provide medical or mental health diagnosis. "
            "It is only a support tool to encourage healthy habits and awareness.\n\n"
            "Students are encouraged to seek professional help when needed."
        )

        text_label = tk.Label(
            main_frame,
            text=about_text,
            font=("Arial", 12),
            bg="#EAF6F6",
            fg="#4F6D7A",
            wraplength=700,
            justify="left"
        )
        text_label.pack(pady=10)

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