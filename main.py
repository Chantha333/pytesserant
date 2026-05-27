import tkinter as tk
from tkinter import ttk

from deep_translator import GoogleTranslator
def translate():
    # 1.get value from sourse input
    source_text= source_input.get("1.0",tk.END)

    # 2.translate with google translate
    translated_text= GoogleTranslator(source="auto",target="km").translate(source_text)

    translated_input.delete("1.0",tk.END)
    translated_input.insert("1.0",translated_text)


root=tk.Tk()
root.title("Translation app")

source_input=tk.Text(root,width=30,height=10)
source_input.pack()

btn_translate=ttk.Button(root,text="Translate",command=translate)
btn_translate.pack()

translated_input=tk.Text(root, width=30,height=10)
translated_input.pack()

root.mainloop()