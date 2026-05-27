import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.geometry("300x200")

def select_file():
    file = filedialog.askopenfilename()
    print("Selected:", file)

btn = tk.Button(root, text="Select File", command=select_file)
btn.pack(pady=50)

root.mainloop()