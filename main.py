import tkinter as tk
from database import create_tables
from welcome import WelcomePage


def main():
    create_tables()

    root = tk.Tk()
    app = WelcomePage(root)
    root.mainloop()


if __name__ == "__main__":
    main()