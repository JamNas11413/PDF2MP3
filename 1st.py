import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx3
import PyPDF2
import os

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read PDF: {e}")
    return text

def text_to_speech(text, output_path):
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1.0)
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)

        engine.save_to_file(text, output_path)
        engine.runAndWait()
        messagebox.showinfo("Success", f"Audiobook saved to:\n{output_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to convert text to speech: {e}")

def browse_pdf():
    file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    if file_path:
        pdf_path_var.set(file_path)

def convert():
    pdf_path = pdf_path_var.get()
    if not pdf_path or not os.path.exists(pdf_path):
        messagebox.showwarning("Warning", "Please select a valid PDF file.")
        return

    text = extract_text_from_pdf(pdf_path)
    if not text.strip():
        messagebox.showwarning("Warning", "No text found in the PDF.")
        return

    output_path = filedialog.asksaveasfilename(defaultextension=".mp3", filetypes=[("MP3 files", "*.mp3")])
    if output_path:
        text_to_speech(text, output_path)

# GUI Setup
app = tk.Tk()
app.title("PDF to Audiobook Converter")
app.geometry("500x200")
app.resizable(False, False)

pdf_path_var = tk.StringVar()

tk.Label(app, text="Select a PDF file:").pack(pady=10)
tk.Entry(app, textvariable=pdf_path_var, width=60).pack()
tk.Button(app, text="Browse", command=browse_pdf).pack(pady=5)
tk.Button(app, text="Convert to Audiobook", command=convert, bg="green", fg="white").pack(pady=20)

app.mainloop()
