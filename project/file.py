import tkinter as tk
from tkinter import filedialog
from PIL import Image,ImageTk

import string

class CaesarCipherApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Caesar Cipher File Encryption/Decryption")
        self.geometry("900x500")
        self.minsize(300,100)
        self.maxsize(900,600)
        self.image = Image.open("D:\daulat\decryption.jpg")
        self.photo = ImageTk.PhotoImage(self.image)

        img_label = tk.Label(image=self.photo)
        img_label.place(x=0, y=0)
        
        
        self.input_file_label = tk.Label( text="Input File:",bg="skyblue",fg="red",font=("comicsansns", 20,"normal"))
        self.input_file_label.place(x=150,y=50)

        self.input_file_entry = tk.Entry( width=30,font=("comicsansns", 20,"normal"))
        self.input_file_entry.place(x=300,y=50)

        self.browse_button = tk.Button( text="Browse",bg="skyblue",bd = 5,fg = "black", font = ('arial', 16, 'bold'),
					width = 5,padx = 10, pady = 5,command=self.browse_file)
        self.browse_button.place(x=770,y=50)

        self.output_file_label = tk.Label( text="Output File:",bg="skyblue",fg="red",font=("comicsansns", 19,"normal"))
        self.output_file_label.place(x=150,y=100)

        self.output_file_entry = tk.Entry( width=30,font=("comicsansns", 20,"normal"))
        self.output_file_entry.place(x=300,y=100)

        self.key_label = tk.Label( text="Encryption/Decryption Key:",bg="skyblue",fg="red",font=("comicsansns", 20,"normal"))
        self.key_label.place(x=300,y=150)

        self.key_entry = tk.Entry(font=("comicsansns", 20,"normal"))
        self.key_entry.place(x=300,y=200)

        self.encrypt_button = tk.Button( text="Encrypt",bg="skyblue",fg = "black", font = ('arial', 16, 'bold'),
					width = 10,padx = 16, pady = 8,bd = 10, command=self.encrypt)
        self.encrypt_button.place(x=300,y=300)

        self.decrypt_button = tk.Button( text="Decrypt",bg="skyblue",fg = "black", font = ('arial', 16, 'bold'),
					width = 10,padx = 16, pady = 8,bd = 10, command=self.decrypt)
        self.decrypt_button.place(x=500,y=300)

        self.result_label = tk.Label( text="",font=("comicsansns", 20,"normal"), fg="green")
        self.result_label.place(x=300,y=400)

    def browse_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if file_path:
            self.input_file_entry.delete(0, tk.END)
            self.input_file_entry.insert(0, file_path)

    def caesar_cipher(self, text, key, mode):
        result = ''
        for char in text:
            if char.isalpha():
                shift = 65 if char.isupper() else 97
                result += chr(((ord(char) - shift + key * mode) % 26) + shift)
            else:
                result += char
        return result

    def encrypt(self):
        key = int(self.key_entry.get())
        input_file = self.input_file_entry.get()
        output_file = self.output_file_entry.get()

        try:
            with open(input_file, 'r') as f:
                plaintext = f.read()
            encrypted_text = self.caesar_cipher(plaintext, key, 1)
            with open(output_file, 'w') as f:
                f.write(encrypted_text)
            self.result_label.config(text="File encrypted successfully!")
        except Exception as e:
            self.result_label.config(text=f"Error: {str(e)}")

    def decrypt(self):
        key = int(self.key_entry.get())
        input_file = self.input_file_entry.get()
        output_file = self.output_file_entry.get()

        try:
            with open(input_file, 'r') as f:
                encrypted_text = f.read()
            decrypted_text = self.caesar_cipher(encrypted_text, key, -1)
            with open(output_file, 'w') as f:
                f.write(decrypted_text)
            self.result_label.config(text="File decrypted successfully!")
        except Exception as e:
            self.result_label.config(text=f"Error: {str(e)}")

if __name__ == "__main__":
    app = CaesarCipherApp()
    app.mainloop()
