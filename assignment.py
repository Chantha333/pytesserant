import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import pytesseract
import pyperclip

# 👉 Set your tesseract path (change if needed)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tessearct.exe"

# Main window
root = tk.Tk()
root.title("Text Extraction App")
root.geometry("700x500")

# Global variable for image path
img_path = None

# ===== Functions =====
def select_file():
    global img_path
    file = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")]
    )
    if file:
        img_path = file
        messagebox.showinfo("Selected", "Image selected successfully!")

def extract_text():
    global img_path
    if not img_path:
        messagebox.showwarning("Warning", "Please select an image first!")
        return
    
    try:
        img = Image.open(img_path)
        text = pytesseract.image_to_string(img, lang='eng')  # add 'khm' if Khmer installed
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, text)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def copy_text():
    text = text_box.get("1.0", tk.END)
    pyperclip.copy(text)
    messagebox.showinfo("Copied", "Text copied to clipboard!")

def save_text():
    text = text_box.get("1.0", tk.END)
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Saved", "File saved successfully!")

# ===== UI =====
frame = tk.Frame(root)
frame.pack(pady=10)

btn_select = tk.Button(frame, text="Select File", command=select_file, width=15)
btn_select.grid(row=0, column=0, padx=5)

btn_extract = tk.Button(frame, text="Extract Text", command=extract_text, width=15)
btn_extract.grid(row=0, column=1, padx=5)

btn_copy = tk.Button(frame, text="Copy Text", command=copy_text, width=15)
btn_copy.grid(row=0, column=2, padx=5)

btn_save = tk.Button(frame, text="Save File", command=save_text, width=15)
btn_save.grid(row=0, column=3, padx=5)

# Text box
text_box = tk.Text(root, wrap="word", font=("Arial", 12))
text_box.pack(expand=True, fill="both", padx=10, pady=10)

# Run app
root.mainloop()