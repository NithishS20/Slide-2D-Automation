import sys
import os

# --- Ensure project root is on Python path ---
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import tkinter as tk
from tkinter import filedialog, messagebox

# ---------------- ICON ----------------

class BCCIcon:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BCC")
        self.root.geometry("80x80+500+300")
        self.root.resizable(False, False)
        self.root.attributes("-topmost", True)

        btn = tk.Button(
            self.root,
            text="BCC",
            font=("Segoe UI", 12, "bold"),
            command=self.open_selector
        )
        btn.pack(expand=True)

        # Drag support
        self.offset_x = 0
        self.offset_y = 0
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.drag)

        self.root.mainloop()

    def start_drag(self, event):
        self.offset_x = event.x
        self.offset_y = event.y

    def drag(self, event):
        x = self.root.winfo_pointerx() - self.offset_x
        y = self.root.winfo_pointery() - self.offset_y
        self.root.geometry(f"+{x}+{y}")

    def open_selector(self):
        self.root.withdraw()
        CalculationSelector(self.root)

# ---------------- STEP 2 ----------------

class CalculationSelector:
    def __init__(self, parent):
        self.parent = parent
        self.win = tk.Toplevel(parent)
        self.win.title("BCC – Calculation Type")
        self.win.geometry("420x260")
        self.win.resizable(False, False)

        tk.Label(
            self.win,
            text="BCC Calculation For",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=20)

        tk.Button(
            self.win,
            text="Uniform Bench Calculation",
            width=30,
            font=("Segoe UI", 11),
            command=self.open_uniform
        ).pack(pady=10)

        tk.Button(
            self.win,
            text="Non-Uniform Bench Calculation",
            width=30,
            font=("Segoe UI", 11),
            command=self.open_non_uniform
        ).pack(pady=10)

        tk.Button(
            self.win,
            text="Cancel",
            command=self.close
        ).pack(pady=15)

    def open_uniform(self):
        self.win.destroy()
        UniformBenchForm(self.parent)

    def open_non_uniform(self):
        self.win.destroy()
        NonUniformBenchForm(self.parent)

    def close(self):
        self.win.destroy()
        self.parent.deiconify()

# ---------------- UNIFORM ----------------

class UniformBenchForm:
    def __init__(self, parent):
        self.parent = parent
        self.win = tk.Toplevel(parent)
        self.win.title("Uniform Bench Coordinates Calculation")
        self.win.geometry("480x420")
        self.win.resizable(False, False)

        tk.Label(
            self.win,
            text="UNIFORM BENCH CO-ORDINATES CALCULATION",
            font=("Segoe UI", 12, "bold")
        ).pack(pady=10)

        self.entries = {}

        # ---- Core input fields ----
        fields = [
            ("Bench Height (H)", "bench_height"),
            ("Bench Width (W)", "bench_width"),
            ("Bench Angle (θ)", "angle_deg"),
            ("Number of Benches", "number_of_benches"),
        ]

        for label, key in fields:
            frame = tk.Frame(self.win)
            frame.pack(pady=5, padx=20, fill="x")

            tk.Label(frame, text=label, width=22, anchor="w").pack(side="left")
            entry = tk.Entry(frame)
            entry.pack(side="right", fill="x", expand=True)

            self.entries[key] = entry

        # ---- Output file name (ONLY ONCE) ----
        frame = tk.Frame(self.win)
        frame.pack(pady=10, padx=20, fill="x")

        tk.Label(
            frame,
            text="Output File Name",
            width=22,
            anchor="w"
        ).pack(side="left")

        self.filename_entry = tk.Entry(frame)
        self.filename_entry.pack(side="right", fill="x", expand=True)
        self.filename_entry.insert(0, "uniform_bench_profile")

        # ---- Transient stress checkbox ----
        self.transient_var = tk.BooleanVar(value=False)

        chk_frame = tk.Frame(self.win)
        chk_frame.pack(pady=10)

        tk.Label(
            chk_frame,
            text="Transient Stress (50 m extension):",
            width=28,
            anchor="w"
        ).pack(side="left")

        tk.Checkbutton(
            chk_frame,
            text="Yes",
            variable=self.transient_var
        ).pack(side="left")

        # ---- Buttons ----
        tk.Button(
            self.win,
            text="Calculate Coordinates",
            command=self.calculate_coordinates
        ).pack(pady=15)

        tk.Button(
            self.win,
            text="Back",
            command=self.back
        ).pack()

    def calculate_coordinates(self):
        try:
            bench_height = float(self.entries["bench_height"].get())
            bench_width = float(self.entries["bench_width"].get())
            angle_deg = float(self.entries["angle_deg"].get())
            number_of_benches = int(self.entries["number_of_benches"].get())

            file_name = self.filename_entry.get().strip()
            if not file_name:
                raise ValueError("Please provide an output file name.")

            transient_length = 50.0 if self.transient_var.get() else 0.0

            from Backend.uniform_bench.calculator import calculate_uniform_bench_coordinates
            from Backend.uniform_bench.exporter import export_uniform_bench_to_csv

            points = calculate_uniform_bench_coordinates(
                bench_height=bench_height,
                bench_width=bench_width,
                angle_deg=angle_deg,
                number_of_benches=number_of_benches,
                transient_length=transient_length
            )

            csv_path = export_uniform_bench_to_csv(points, file_name=file_name)

            messagebox.showinfo(
                "Success",
                f"Coordinates calculated successfully.\n\nSaved at:\n{csv_path}"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def back(self):
        self.win.destroy()
        self.parent.deiconify()

        # ---- Transient Stress Checkbox ----
        self.transient_var = tk.BooleanVar(value=False)

        chk_frame = tk.Frame(self.win)
        chk_frame.pack(pady=10)

        tk.Label(
            chk_frame,
            text="Transient Stress (50 m extension):",
            width=25,
            anchor="w"
        ).pack(side="left")

        tk.Checkbutton(
            chk_frame,
            text="Yes",
            variable=self.transient_var
        ).pack(side="left")

        # ---- Buttons ----
        tk.Button(
            self.win,
            text="Calculate Coordinates",
            command=self.calculate_coordinates
        ).pack(pady=15)

        tk.Button(
            self.win,
            text="Back",
            command=self.back
        ).pack()

    def calculate_coordinates(self):
        try:
            bench_height = float(self.entries["bench_height"].get())
            bench_width = float(self.entries["bench_width"].get())
            angle_deg = float(self.entries["angle_deg"].get())
            number_of_benches = int(self.entries["number_of_benches"].get())

            # Transient stress logic
            transient_length = 50.0 if self.transient_var.get() else 0.0

            # ---- BACKEND CALL (DIRECT) ----
            from Backend.uniform_bench.calculator import calculate_uniform_bench_coordinates
            from Backend.uniform_bench.exporter import export_uniform_bench_to_csv
            file_name = self.filename_entry.get().strip()
            if not file_name:
                raise ValueError("Please provide a file name.")

            points = calculate_uniform_bench_coordinates(
                bench_height=bench_height,
                bench_width=bench_width,
                angle_deg=angle_deg,
                number_of_benches=number_of_benches,
                transient_length=transient_length
            )

            CSV_path = export_uniform_bench_to_csv(points, file_name=file_name)
            messagebox.showinfo(
                "Success",
                f"Coordinates calculated successfully.\n\nSaved at:\n{CSV_path
                                                                      }"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def back(self):
        self.win.destroy()
        self.parent.deiconify()


# ---------------- NON-UNIFORM ----------------

class NonUniformBenchForm:
    def __init__(self, parent):
        self.parent = parent
        self.win = tk.Toplevel(parent)
        self.win.title("Non-Uniform Bench Coordinates Calculation")
        self.win.geometry("450x260")
        self.win.resizable(False, False)

        tk.Label(
            self.win,
            text="NON-UNIFORM BENCH CO-ORDINATES CALCULATION",
            font=("Segoe UI", 12, "bold")
        ).pack(pady=15)

        tk.Label(
            self.win,
            text="Import Bench Sequence (CSV / Excel)\n"
                 "File must contain Height, Width and Angle",
            justify="center"
        ).pack(pady=10)

        tk.Button(
            self.win,
            text="Import File",
            command=self.import_file
        ).pack(pady=10)

        tk.Button(
            self.win,
            text="Back",
            command=self.back
        ).pack(pady=10)

    def import_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("CSV Files", "*.csv"), ("Excel Files", "*.xlsx")]
        )
        if file_path:
            messagebox.showinfo(
                "File Selected",
                f"Selected:\n{file_path}\n\nProcessing will be added later."
            )

    def back(self):
        self.win.destroy()
        self.parent.deiconify()

# ---------------- START ----------------

if __name__ == "__main__":
    BCCIcon()
