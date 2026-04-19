import tkinter as tk
from tkinter import ttk, messagebox
from .fetcher import fetch_and_export

PERIODS = ["1mo", "2mo", "3mo", "1y", "2y", "5y", "max"]


def run_gui():
    root = tk.Tk()
    root.title("Ticker to CSV")
    root.resizable(False, False)

    pad = {"padx": 12, "pady": 8}

    tk.Label(root, text="Ticker").grid(row=0, column=0, sticky="e", **pad)
    ticker_var = tk.StringVar()
    ticker_entry = tk.Entry(root, textvariable=ticker_var, width=22)
    ticker_entry.grid(row=0, column=1, sticky="w", **pad)

    tk.Label(root, text="Period").grid(row=1, column=0, sticky="e", **pad)
    period_var = tk.StringVar(value="1y")
    period_menu = ttk.Combobox(root, textvariable=period_var, values=PERIODS, state="readonly", width=20)
    period_menu.grid(row=1, column=1, sticky="w", **pad)

    def on_fetch():
        ticker = ticker_var.get().strip().upper()
        period = period_var.get()

        if not ticker:
            messagebox.showerror("Error", "Ticker symbol cannot be empty.")
            return

        fetch_btn.config(state="disabled", text="Fetching...")
        root.update()

        try:
            path = fetch_and_export(ticker, period)
            messagebox.showinfo("Done", f"Exported to:\n{path}")
        except Exception as exc:
            messagebox.showerror("Error", str(exc))
        finally:
            fetch_btn.config(state="normal", text="Fetch")

    fetch_btn = tk.Button(root, text="Fetch", command=on_fetch, width=24)
    fetch_btn.grid(row=2, column=0, columnspan=2, pady=(4, 14))

    ticker_entry.focus()
    root.mainloop()
