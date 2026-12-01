"""OTP & Password Generator - Main Application Module."""

import tkinter as tk
from tkinter import ttk, messagebox

from generator import generate_otp, generate_password


class OTPOGeneratorApp:
    """Main application window for the OTP & Password Generator."""

    def __init__(self, root):
        self.root = root
        self.root.title("OTP & Password Generator")
        self.root.geometry("500x450")
        self.root.minsize(400, 350)

        # Configure style
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Main frame
        self.main_frame = ttk.Frame(root, padding=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Notebook (tabs)
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        # OTP Tab
        self.otp_frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.otp_frame, text="OTP Generator")

        # Password Tab
        self.pw_frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.pw_frame, text="Password Generator")

        # --- OTP Tab Layout ---
        ttk.Label(self.otp_frame, text="OTP Length:").pack(anchor=tk.W)

        self.otp_length_var = tk.IntVar(value=6)
        self.otp_length_frame = ttk.Frame(self.otp_frame)
        self.otp_length_frame.pack(fill=tk.X, pady=5)

        for length in (4, 6, 8):
            ttk.Radiobutton(
                self.otp_length_frame,
                text=f"{length} digits",
                variable=self.otp_length_var,
                value=length,
            ).pack(side=tk.LEFT)

        ttk.Button(self.otp_frame, text="Generate OTP", command=self._on_generate_otp).pack(
            fill=tk.X, pady=8
        )

        self.otp_result_var = tk.StringVar(value="")
        ttk.Label(self.otp_frame, textvariable=self.otp_result_var, font=("Consolas", 14)).pack(
            fill=tk.X, pady=5
        )

        ttk.Button(self.otp_frame, text="Copy OTP", command=self._on_copy_otp).pack(
            fill=tk.X, pady=2
        )

        self.otp_status_var = tk.StringVar(value="")
        ttk.Label(self.otp_frame, textvariable=self.otp_status_var, foreground="green").pack(
            fill=tk.X, pady=2
        )

        # --- Password Tab Layout ---
        ttk.Label(self.pw_frame, text="Password Length:").pack(anchor=tk.W)

        self.pw_length_var = tk.IntVar(value=16)
        pw_length_frame = ttk.Frame(self.pw_frame)
        pw_length_frame.pack(fill=tk.X, pady=5)

        ttk.Entry(pw_length_frame, textvariable=self.pw_length_var, width=8).pack(
            side=tk.LEFT
        )

        ttk.Label(pw_length_frame, text="characters").pack(side=tk.LEFT, padx=4)

        ttk.Label(self.pw_frame, text="Character categories:").pack(anchor=tk.W, pady=(8, 0))

        self.pw_vars = {
            "Uppercase": tk.BooleanVar(value=True),
            "Lowercase": tk.BooleanVar(value=True),
            "Digits": tk.BooleanVar(value=True),
            "Symbols": tk.BooleanVar(value=True),
        }

        categories_frame = ttk.Frame(self.pw_frame)
        categories_frame.pack(fill=tk.X, pady=4)

        for i, (label, var) in enumerate(self.pw_vars.items()):
            ttk.Checkbutton(
                categories_frame,
                text=label,
                variable=var,
            ).grid(row=0, column=i, padx=2, sticky=tk.W)

        ttk.Button(self.pw_frame, text="Generate Password", command=self._on_generate_password).pack(
            fill=tk.X, pady=8
        )

        self.pw_result_var = tk.StringVar(value="")
        ttk.Label(self.pw_frame, textvariable=self.pw_result_var, font=("Consolas", 12)).pack(
            fill=tk.X, pady=5
        )

        ttk.Button(self.pw_frame, text="Copy Password", command=self._on_copy_password).pack(
            fill=tk.X, pady=2
        )

        self.pw_status_var = tk.StringVar(value="")
        ttk.Label(self.pw_frame, textvariable=self.pw_status_var, foreground="green").pack(
            fill=tk.X, pady=2
        )

    # --- OTP Event Handlers ---
    def _on_generate_otp(self):
        length = self.otp_length_var.get()
        try:
            otp = generate_otp(length=length)
            self.otp_result_var.set(otp)
            self.otp_status_var.set(f"Generated {length}-digit OTP")
        except ValueError as e:
            self.otp_status_var.set(f"Error: {e}")
            self.otp_result_var.set("")

    def _on_copy_otp(self):
        otp = self.otp_result_var.get()
        if not otp:
            self.otp_status_var.set("Nothing to copy")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(otp)
        self.otp_status_var.set("OTP copied to clipboard")

    # --- Password Event Handlers ---
    def _on_generate_password(self):
        length = self.pw_length_var.get()
        uppercase = self.pw_vars["Uppercase"].get()
        lowercase = self.pw_vars["Lowercase"].get()
        digits = self.pw_vars["Digits"].get()
        symbols = self.pw_vars["Symbols"].get()

        try:
            pw = generate_password(
                length=length,
                uppercase=uppercase,
                lowercase=lowercase,
                digits=digits,
                symbols=symbols,
            )
            self.pw_result_var.set(pw)
            self.pw_status_var.set("Password generated")
        except ValueError as e:
            self.pw_status_var.set(f"Error: {e}")
            self.pw_result_var.set("")

    def _on_copy_password(self):
        pw = self.pw_result_var.get()
        if not pw:
            self.pw_status_var.set("Nothing to copy")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(pw)
        self.pw_status_var.set("Password copied to clipboard")


def main():
    root = tk.Tk()
    app = OTPOGeneratorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()