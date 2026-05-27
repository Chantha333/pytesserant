import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import pytesseract
import pyperclip

# កែតម្រូវផ្លូវទៅកាន់ Tesseract ឱ្យត្រូវតាមម៉ាស៊ីនរបស់អ្នក
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def select_file():
    global img_path
    file = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")]
    )
    if file:
        img_path = file
        lbl_status.config(text=f"Selected: {file.split('/')[-1]}", fg="blue")

def extract_text():
    global img_path
    if not img_path:
        messagebox.showwarning("Warning", "សូមជ្រើសរើសរូបភាពជាមុនសិន!")
        return
    
    try:
        img = Image.open(img_path)
        # ប្រើ 'khm+eng' ដើម្បីអានទាំងខ្មែរ និងអង់គ្លេស
        text = pytesseract.image_to_string(img, lang='khm+eng')
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, text)
        lbl_status.config(text="Extraction Complete!", fg="green")
    except Exception as e:
        messagebox.showerror("Error", f"រកមិនឃើញកម្មវិធី Tesseract ទេ! សូមពិនិត្យមើលផ្លូវ Path ម្តងទៀត។")

def copy_text():
    text = text_box.get("1.0", tk.END).strip()
    if text:
        pyperclip.copy(text)
        messagebox.showinfo("Copied", "បានចម្លងអត្ថបទរួចរាល់!")

def save_text():
    text = text_box.get("1.0", tk.END).strip()
    if text:
        file = filedialog.asksaveasfilename(defaultextension=".txt")
        if file:
            with open(file, "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo("Saved", "បានរក្សាទុកឯកសាររួចរាល់!")

# បង្កើតផ្ទាំងកម្មវិធី
root = tk.Tk()
root.title("Khmer OCR App")
root.geometry("700x600")

img_path = None

# --- ផ្នែកប៊ូតុងបញ្ជា (ដាក់នៅខាងលើបង្អស់ដើម្បីកុំឱ្យបាត់) ---
top_frame = tk.Frame(root)
top_frame.pack(pady=20)

btn_select = tk.Button(top_frame, text="📁 Select File", command=select_file, width=15, height=2)
btn_select.grid(row=0, column=0, padx=5)

btn_extract = tk.Button(top_frame, text="🔍 Extract Text", command=extract_text, width=15, height=2, bg="#4CAF50", fg="white")
btn_extract.grid(row=0, column=1, padx=5)

btn_copy = tk.Button(top_frame, text="📋 Copy Text", command=copy_text, width=15, height=2)
btn_copy.grid(row=0, column=2, padx=5)

btn_save = tk.Button(top_frame, text="💾 Save File", command=save_text, width=15, height=2)
btn_save.grid(row=0, column=3, padx=5)

# បង្ហាញឈ្មោះហ្វាលដែលបានជ្រើសរើស
lbl_status = tk.Label(root, text="No file selected", font=("Arial", 9))
lbl_status.pack()

# --- ប្រអប់អត្ថបទ (ដាក់នៅកណ្តាល) ---
text_box = tk.Text(root, wrap="word", font=("Khmer OS Battambang", 12))
text_box.pack(expand=True, fill="both", padx=20, pady=10)

root.mainloop()