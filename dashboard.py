import tkinter as tk
from tkinter import messagebox
from utils import (
    get_motivation_quote, 
    get_reflection_prompt, 
    speak_text, 
    center_window
)
from checkin import (
    save_checkin,
    determine_followup_category,
    get_followup_questions,
    generate_followup_recommendation
)
from profile import ProfilePage
from about import AboutPage
from analysis import get_dashboard_summary


class DashboardPage:
    def __init__(self, root, user_data):
        self.root = root
        self.user_data = user_data
        self.build_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def build_page(self):
        self.clear_window()

        self.root.title("Dashboard - Student Wellbeing Companion")
        center_window(self.root, 950, 650)
        self.root.configure(bg="#EAF6F6")
        self.root.resizable(False, False)

        full_name = self.user_data[1]
        summary = get_dashboard_summary(self.user_data[0])

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        header_frame = tk.Frame(main_frame, bg="#EAF6F6")
        header_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(
            header_frame,
            text="Student Wellbeing Dashboard",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack()

        welcome_label = tk.Label(
            header_frame,
            text=f"Welcome, {full_name}",
            font=("Arial", 13),
            bg="#EAF6F6",
            fg="#355C7D"
        )
        welcome_label.pack(pady=5)

        quote_label = tk.Label(
            header_frame,
            text=get_motivation_quote(),
            font=("Arial", 11, "italic"),
            bg="#EAF6F6",
            fg="#4F6D7A",
            wraplength=600,
            justify="center"
        )
        quote_label.pack(pady=10)

        summary_frame = tk.Frame(main_frame, bg="white", padx=20, pady=10)
        summary_frame.pack(fill="x", pady=(0, 20))

        tk.Label(
            summary_frame,
            text="Dashboard Summary",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(
            summary_frame,
            text=f"Total Check-Ins: {summary['total']}",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w")

        tk.Label(
            summary_frame,
            text=f"Latest Mood: {summary['latest_mood']}",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w")

        tk.Label(
            summary_frame,
            text=f"Latest Date: {summary['latest_date']}",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w")

        tk.Label(
            summary_frame,
            text=f"Average Stress Level: {summary['avg_stress']}",
            bg="white",
            font=("Arial", 11)
        ).pack(anchor="w")

        nav_frame = tk.Frame(main_frame, bg="#EAF6F6")
        nav_frame.pack(pady=10)

        checkin_button = tk.Button(
            nav_frame,
            text="Daily Check-In",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.open_checkin
        )
        checkin_button.grid(row=0, column=0, padx=10, pady=10)

        records_button = tk.Button(
            nav_frame,
            text="Records",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.open_records
        )
        records_button.grid(row=0, column=1, padx=10, pady=10)

        analysis_button = tk.Button(
            nav_frame,
            text="Analysis",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.open_analysis
        )
        analysis_button.grid(row=1, column=0, padx=10, pady=10)

        profile_button = tk.Button(
            nav_frame,
            text="Profile",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.open_profile
        )
        profile_button.grid(row=1, column=1, padx=10, pady=10)

        about_button = tk.Button(
            nav_frame,
            text="About App",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.open_about
        )
        about_button.grid(row=2, column=0, padx=10, pady=10)

        logout_button = tk.Button(
            nav_frame,
            text="Logout",
            font=("Arial", 11, "bold"),
            bg="#D9534F",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.logout
        )
        logout_button.grid(row=2, column=1, padx=10, pady=10)

    def open_checkin(self):
        self.clear_window()

        self.root.title("Daily Check-In - Student Wellbeing Companion")
        center_window(self.root, 900, 600)
        self.root.configure(bg="#EAF6F6")

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        title_label = tk.Label(
            main_frame,
            text="Daily Check-In",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(10, 20))

        prompt_label = tk.Label(
            main_frame,
            text=f"Reflection Prompt: {get_reflection_prompt()}",
            font=("Arial", 11, "italic"),
            bg="#EAF6F6",
            fg="#4F6D7A",
            wraplength=700,
            justify="center"
        )
        prompt_label.pack(pady=(0, 20))

        form_frame = tk.Frame(main_frame, bg="white", padx=30, pady=30)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Mood", font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=8)
        self.mood_var = tk.StringVar(value="Happy")
        mood_menu = tk.OptionMenu(form_frame, self.mood_var, "Happy", "Neutral", "Sad", "Stressed")
        mood_menu.config(font=("Arial", 10), width=20)
        mood_menu.grid(row=0, column=1, pady=8)

        tk.Label(form_frame, text="Stress Level (1-10)", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=8)
        self.stress_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        self.stress_entry.grid(row=1, column=1, pady=8)

        tk.Label(form_frame, text="Sleep Hours", font=("Arial", 11), bg="white").grid(row=2, column=0, sticky="w", pady=8)
        self.sleep_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        self.sleep_entry.grid(row=2, column=1, pady=8)

        tk.Label(form_frame, text="Energy Level (1-10)", font=("Arial", 11), bg="white").grid(row=3, column=0, sticky="w", pady=8)
        self.energy_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        self.energy_entry.grid(row=3, column=1, pady=8)

        tk.Label(form_frame, text="Notes", font=("Arial", 11), bg="white").grid(row=4, column=0, sticky="nw", pady=8)
        self.notes_text = tk.Text(form_frame, font=("Arial", 11), width=30, height=5)
        self.notes_text.grid(row=4, column=1, pady=8)

        button_frame = tk.Frame(main_frame, bg="#EAF6F6")
        button_frame.pack(pady=20)

        save_button = tk.Button(
            button_frame,
            text="Save Check-In",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.submit_checkin
        )
        save_button.grid(row=0, column=0, padx=10)

        back_button = tk.Button(
            button_frame,
            text="Back to Dashboard",
            font=("Arial", 11, "bold"),
            bg="#6C757D",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.build_page
        )
        back_button.grid(row=0, column=1, padx=10)

    def submit_checkin(self):
        mood = self.mood_var.get()
        stress_level = self.stress_entry.get().strip()
        sleep_hours = self.sleep_entry.get().strip()
        energy_level = self.energy_entry.get().strip()
        notes = self.notes_text.get("1.0", tk.END).strip()

        if not stress_level or not sleep_hours or not energy_level:
            messagebox.showerror("Input Error", "Stress level, sleep hours, and energy level are required.")
            return

        try:
            stress_level = int(stress_level)
            sleep_hours = float(sleep_hours)
            energy_level = int(energy_level)
        except ValueError:
            messagebox.showerror(
                "Input Error",
                "Stress level and energy level must be whole numbers, while sleep hours can be a number like 7 or 7.5."
            )
            return

        if stress_level < 1 or stress_level > 10:
            messagebox.showerror("Input Error", "Stress level must be between 1 and 10.")
            return

        if energy_level < 1 or energy_level > 10:
            messagebox.showerror("Input Error", "Energy level must be between 1 and 10.")
            return

        if sleep_hours < 0 or sleep_hours > 24:
            messagebox.showerror("Input Error", "Sleep hours must be between 0 and 24.")
            return

        user_id = self.user_data[0]

        self.pending_checkin_data = {
            "user_id": user_id,
            "mood": mood,
            "stress_level": stress_level,
            "sleep_hours": sleep_hours,
            "energy_level": energy_level,
            "notes": notes
        }

        category = determine_followup_category(mood, stress_level, sleep_hours, energy_level)
        questions = get_followup_questions(category)

        self.followup_category = category
        self.followup_questions = questions

        self.show_followup_questions_page()

    def show_followup_questions_page(self):
        self.clear_window()

        self.root.title("Follow-Up Questions - Student Wellbeing Companion")
        center_window(self.root, 900, 600)
        self.root.configure(bg="#EAF6F6")

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        title_label = tk.Label(
            main_frame,
            text="A Few Follow-Up Questions",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(20, 10))

        subtitle_label = tk.Label(
            main_frame,
            text="Your first check-in has been noted. Please answer these short questions so I can understand your situation better.",
            font=("Arial", 12),
            bg="#EAF6F6",
            fg="#355C7D",
            wraplength=750,
            justify="center"
        )
        subtitle_label.pack(pady=(0, 20))

        form_frame = tk.Frame(main_frame, bg="white", padx=30, pady=30)
        form_frame.pack(pady=10, fill="x")

        self.followup_answer_vars = []

        answer_options = ["Not at all", "A little", "A lot"]

        for i, question in enumerate(self.followup_questions):
            question_label = tk.Label(
                form_frame,
                text=question,
                font=("Arial", 11),
                bg="white",
                fg="#333333",
                wraplength=650,
                justify="left",
                anchor="w"
            )
            question_label.grid(row=i * 2, column=0, sticky="w", pady=(10, 4))

            answer_var = tk.StringVar(value="A little")
            self.followup_answer_vars.append(answer_var)

            option_menu = tk.OptionMenu(form_frame, answer_var, *answer_options)
            option_menu.config(font=("Arial", 10), width=15)
            option_menu.grid(row=i * 2 + 1, column=0, sticky="w", pady=(0, 8))

        button_frame = tk.Frame(main_frame, bg="#EAF6F6")
        button_frame.pack(pady=25)

        continue_button = tk.Button(
            button_frame,
            text="Continue",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=15,
            height=2,
            bd=0,
            command=self.process_followup_answers
        )
        continue_button.grid(row=0, column=0, padx=10)

        back_button = tk.Button(
            button_frame,
            text="Back",
            font=("Arial", 11, "bold"),
            bg="#6C757D",
            fg="white",
            width=15,
            height=2,
            bd=0,
            command=self.open_checkin
        )
        back_button.grid(row=0, column=1, padx=10)

    def process_followup_answers(self):
        answers = [var.get() for var in self.followup_answer_vars]

        mood = self.pending_checkin_data["mood"]
        stress_level = self.pending_checkin_data["stress_level"]
        sleep_hours = self.pending_checkin_data["sleep_hours"]
        energy_level = self.pending_checkin_data["energy_level"]
        notes = self.pending_checkin_data["notes"]
        user_id = self.pending_checkin_data["user_id"]

        recommendation = generate_followup_recommendation(
            self.followup_category,
            mood,
            stress_level,
            sleep_hours,
            energy_level,
            answers
        )

        success, _ = save_checkin(
            user_id,
            mood,
            stress_level,
            sleep_hours,
            energy_level,
            notes,
            recommendation
        )

        if success:
            self.latest_recommendation = recommendation
            self.show_recommendation_page()

    def show_recommendation_page(self):
        self.clear_window()

        self.root.title("Recommendation - Student Wellbeing Companion")
        center_window(self.root, 900, 600)
        self.root.configure(bg="#EAF6F6")
        self.root.resizable(False, False)

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=30, pady=30)

        title_label = tk.Label(
            main_frame,
            text="Your Recommendation",
            font=("Arial", 24, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(10, 10))

        subtitle_label = tk.Label(
            main_frame,
            text="Based on your check-in and follow-up answers, here is a supportive message for you.",
            font=("Arial", 12),
            bg="#EAF6F6",
            fg="#355C7D",
            wraplength=700,
            justify="center"
        )
        subtitle_label.pack(pady=(0, 25))

        recommendation_card = tk.Frame(
            main_frame,
            bg="white",
            bd=1,
            relief="solid",
            padx=25,
            pady=25
        )
        recommendation_card.pack(fill="x", pady=10)

        card_title = tk.Label(
            recommendation_card,
            text="Support Message",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#1F3B4D"
        )
        card_title.pack(anchor="w", pady=(0, 12))

        recommendation_label = tk.Label(
            recommendation_card,
            text=self.latest_recommendation,
            font=("Arial", 12),
            bg="white",
            fg="#333333",
            wraplength=760,
            justify="left"
        )
        recommendation_label.pack(anchor="w")

        note_label = tk.Label(
            main_frame,
            text="Take a moment to reflect on this message and choose what support you need next.",
            font=("Arial", 10, "italic"),
            bg="#EAF6F6",
            fg="#4F6D7A",
            wraplength=700,
            justify="center"
        )
        note_label.pack(pady=(20, 25))

        button_frame = tk.Frame(main_frame, bg="#EAF6F6")
        button_frame.pack(pady=10)

        speak_button = tk.Button(
            button_frame,
            text="Speak Recommendation",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=lambda: speak_text(self.latest_recommendation)
        )
        speak_button.grid(row=0, column=0, padx=12)

        dashboard_button = tk.Button(
            button_frame,
            text="Back to Dashboard",
            font=("Arial", 11, "bold"),
            bg="#6C757D",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.build_page
        )
        dashboard_button.grid(row=0, column=1, padx=12)

    def open_records(self):
        from records import get_user_records

        self.clear_window()

        self.root.title("Records - Student Wellbeing Companion")
        center_window(self.root, 1000, 650)
        self.root.configure(bg="#EAF6F6")

        user_id = self.user_data[0]
        records = get_user_records(user_id)

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=5)

        title_label = tk.Label(
            main_frame,
            text="Your Wellbeing Records",
            font=("Arial", 20, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(10, 10))

        count_label = tk.Label(
            main_frame,
            text=f"Total Records: {len(records)}",
            font=("Arial", 11),
            bg="#EAF6F6",
            fg="#355C7D"
        )
        count_label.pack(pady=(0, 15))

        if not records:
            no_data_label = tk.Label(
                main_frame,
                text="No records found. Start by adding a daily check-in.",
                font=("Arial", 12),
                bg="#EAF6F6",
                fg="#4F6D7A"
            )
            no_data_label.pack(pady=20)
        else:
            records_container = tk.Frame(main_frame, bg="#EAF6F6")
            records_container.pack(fill="both", expand=True)

            for record in records:
                record_id = record[0]
                mood = record[1]
                stress = record[2]
                sleep = record[3]
                energy = record[4]
                notes = record[5]
                log_date = record[6]
                recommendation = record[7]

                card_frame = tk.Frame(
                    records_container,
                    bg="white",
                    bd=1,
                    relief="solid",
                    padx=15,
                    pady=12
                )
                card_frame.pack(fill="x", pady=8)

                date_label = tk.Label(
                    card_frame,
                    text=f"Date: {log_date}",
                    font=("Arial", 10, "bold"),
                    bg="white",
                    fg="#1F3B4D",
                    anchor="w"
                )
                date_label.pack(anchor="w", pady=(0, 6))

                details_label = tk.Label(
                    card_frame,
                    text=f"Mood: {mood} | Stress: {stress} | Sleep: {sleep} hrs | Energy: {energy}",
                    font=("Arial", 10),
                    bg="white",
                    fg="#333333",
                    wraplength=850,
                    justify="left",
                    anchor="w"
                )
                details_label.pack(anchor="w", pady=(0, 6))

                notes_text = notes if notes else "No notes added."

                notes_label = tk.Label(
                    card_frame,
                    text=f"Notes: {notes_text}",
                    font=("Arial", 10, "italic"),
                    bg="white",
                    fg="#555555",
                    wraplength=850,
                    justify="left",
                    anchor="w"
                )
                notes_label.pack(anchor="w", pady=(0, 10))

                recommendation_text = recommendation if recommendation else "No recommendation saved."

                recommendation_label = tk.Label(
                    card_frame,
                    text=f"Recommendation: {recommendation_text}",
                    font=("Arial", 10),
                    bg="white",
                    fg="#355C7D",
                    wraplength=850,
                    justify="left",
                    anchor="w"
                )
                recommendation_label.pack(anchor="w", pady=(0, 10))

                button_frame = tk.Frame(card_frame, bg="white")
                button_frame.pack(fill="x")

                edit_button = tk.Button(
                    button_frame,
                    text="Edit",
                    font=("Arial", 10, "bold"),
                    bg="#5DADEC",
                    fg="white",
                    width=10,
                    bd=0,
                    command=lambda rid=record_id: self.open_edit_record(rid)
                )
                edit_button.pack(side="left", padx=5)

                delete_button = tk.Button(
                    button_frame,
                    text="Delete",
                    font=("Arial", 10, "bold"),
                    bg="#D9534F",
                    fg="white",
                    width=10,
                    bd=0,
                    command=lambda rid=record_id: self.remove_record(rid)
                )
                delete_button.pack(side="right", padx=5)

        back_button = tk.Button(
            main_frame,
            text="Back to Dashboard",
            font=("Arial", 11, "bold"),
            bg="#6C757D",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.build_page
        )
        back_button.pack(pady=20)

    def open_edit_record(self, record_id):
        from records import get_user_records, update_record

        self.clear_window()

        self.root.title("Edit Record - Student Wellbeing Companion")
        center_window(self.root, 1000, 650)
        self.root.configure(bg="#EAF6F6")

        user_id = self.user_data[0]
        records = get_user_records(user_id)

        selected = None
        for record in records:
            if record[0] == record_id:
                selected = record
                break

        if not selected:
            messagebox.showerror("Error", "Record not found.")
            self.open_records()
            return

        _, mood, stress, sleep, energy, notes, log_date = selected

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        title_label = tk.Label(
            main_frame,
            text="Edit Record",
            font=("Arial", 20, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(10, 20))

        form_frame = tk.Frame(main_frame, bg="white", padx=30, pady=30)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Mood", font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=8)
        mood_var = tk.StringVar(value=mood)
        mood_menu = tk.OptionMenu(form_frame, mood_var, "Happy", "Neutral", "Sad", "Stressed")
        mood_menu.config(font=("Arial", 10), width=20)
        mood_menu.grid(row=0, column=1, pady=8)

        tk.Label(form_frame, text="Stress Level (1-10)", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=8)
        stress_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        stress_entry.insert(0, str(stress))
        stress_entry.grid(row=1, column=1, pady=8)

        tk.Label(form_frame, text="Sleep Hours", font=("Arial", 11), bg="white").grid(row=2, column=0, sticky="w", pady=8)
        sleep_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        sleep_entry.insert(0, str(sleep))
        sleep_entry.grid(row=2, column=1, pady=8)

        tk.Label(form_frame, text="Energy Level (1-10)", font=("Arial", 11), bg="white").grid(row=3, column=0, sticky="w", pady=8)
        energy_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        energy_entry.insert(0, str(energy))
        energy_entry.grid(row=3, column=1, pady=8)

        tk.Label(form_frame, text="Notes", font=("Arial", 11), bg="white").grid(row=4, column=0, sticky="nw", pady=8)
        notes_text = tk.Text(form_frame, font=("Arial", 11), width=30, height=5)
        notes_text.insert("1.0", notes if notes else "")
        notes_text.grid(row=4, column=1, pady=8)

        def save_changes():
            try:
                new_stress = int(stress_entry.get().strip())
                new_sleep = float(sleep_entry.get().strip())
                new_energy = int(energy_entry.get().strip())
            except ValueError:
                messagebox.showerror("Error", "Stress and energy must be whole numbers, and sleep must be a valid number.")
                return

            if new_stress < 1 or new_stress > 10:
                messagebox.showerror("Error", "Stress level must be between 1 and 10.")
                return

            if new_energy < 1 or new_energy > 10:
                messagebox.showerror("Error", "Energy level must be between 1 and 10.")
                return

            if new_sleep < 0 or new_sleep > 24:
                messagebox.showerror("Error", "Sleep hours must be between 0 and 24.")
                return

            update_record(
                record_id,
                user_id,
                mood_var.get(),
                new_stress,
                new_sleep,
                new_energy,
                notes_text.get("1.0", tk.END).strip()
            )

            messagebox.showinfo("Success", "Record updated successfully.")
            self.open_records()

        button_frame = tk.Frame(main_frame, bg="#EAF6F6")
        button_frame.pack(pady=20)

        save_button = tk.Button(
            button_frame,
            text="Save Changes",
            font=("Arial", 11, "bold"),
            bg="#5DADEC",
            fg="white",
            width=15,
            height=2,
            bd=0,
            command=save_changes
        )
        save_button.grid(row=0, column=0, padx=10)

        cancel_button = tk.Button(
            button_frame,
            text="Cancel",
            font=("Arial", 11, "bold"),
            bg="#6C757D",
            fg="white",
            width=15,
            height=2,
            bd=0,
            command=self.open_records
        )
        cancel_button.grid(row=0, column=1, padx=10)

    def remove_record(self, record_id):
        from records import delete_record

        confirm = messagebox.askyesno(
            "Delete Record",
            "Are you sure you want to delete this record?"
        )

        if confirm:
            user_id = self.user_data[0]
            delete_record(record_id, user_id)
            messagebox.showinfo("Deleted", "Record deleted successfully.")
            self.open_records()

    def open_analysis(self):
        from analysis import analyze_user_data

        self.clear_window()

        self.root.title("Analysis - Student Wellbeing Companion")
        center_window(self.root, 900, 650)
        self.root.configure(bg="#EAF6F6")

        user_id = self.user_data[0]
        summary, recommendation = analyze_user_data(user_id)

        main_frame = tk.Frame(self.root, bg="#EAF6F6")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        title_label = tk.Label(
            main_frame,
            text="Wellbeing Analysis",
            font=("Arial", 22, "bold"),
            bg="#EAF6F6",
            fg="#1F3B4D"
        )
        title_label.pack(pady=(10, 20))

        if summary is None:
            no_data_label = tk.Label(
                main_frame,
                text=recommendation,
                font=("Arial", 12),
                bg="#EAF6F6",
                fg="#4F6D7A"
            )
            no_data_label.pack(pady=20)
        else:
            summary_frame = tk.Frame(main_frame, bg="white", padx=20, pady=20)
            summary_frame.pack(fill="x", pady=10)

            summary_title = tk.Label(
                summary_frame,
                text="Summary",
                font=("Arial", 14, "bold"),
                bg="white"
            )
            summary_title.pack(anchor="w")

            summary_label = tk.Label(
                summary_frame,
                text=summary,
                font=("Arial", 12),
                bg="white",
                justify="left"
            )
            summary_label.pack(anchor="w", pady=10)

            rec_frame = tk.Frame(main_frame, bg="white", padx=20, pady=20)
            rec_frame.pack(fill="x", pady=10)

            rec_title = tk.Label(
                rec_frame,
                text="Recommendation",
                font=("Arial", 14, "bold"),
                bg="white"
            )
            rec_title.pack(anchor="w")

            rec_label = tk.Label(
                rec_frame,
                text=recommendation,
                font=("Arial", 12),
                bg="white",
                wraplength=800,
                justify="left"
            )
            rec_label.pack(anchor="w", pady=10)

        back_button = tk.Button(
            main_frame,
            text="Back to Dashboard",
            font=("Arial", 11, "bold"),
            bg="#6C757D",
            fg="white",
            width=18,
            height=2,
            bd=0,
            command=self.build_page
        )
        back_button.pack(pady=20)

    def open_profile(self):
        ProfilePage(self.root, self.user_data, self.build_page)

    def open_about(self):
        AboutPage(self.root, self.build_page)

    def logout(self):
        from welcome import WelcomePage
        WelcomePage(self.root)