import tkinter as tk
from tkinter import*
from tkinter import filedialog,messagebox
from PIL import Image, ImageTk
import sampleprj
import project
root=tk.Tk()   

root.geometry("800x600")
root.minsize(300,100)
root.maxsize(900,600)

        
l=Label(text="ENCRYPTION AND DECRYPTION",bg="skyblue",fg="red",font=("comicsansms",19,"bold"),borderwidth=4,relief="sunken")
l.place(x=200,y=50)   

class CaesarCipherGUI:
    def __init__(self):
        root.title("Caesar Cipher GUI")  # Set the title for the main window
        self.plaintext = tk.StringVar(value="")
        self.ciphertext = tk.StringVar(value="")
        self.key = tk.IntVar(value=0)

        self.create_interface()

    def create_interface(self):
        FONT = ("comicsansns", 20, "bold")

        root.geometry("900x500")
        root.minsize(300, 100)
        root.maxsize(900, 600)
        root.title('ENCRYPTION AND DECRYPTION')

        self.image = Image.open("D:\daulat\decryption.jpg")
        self.photo = ImageTk.PhotoImage(self.image)

        img_label = tk.Label(image=self.photo)
        img_label.place(x=0, y=0)

        # Plaintext controls
        self.plain_label = tk.Label(root, text="Plaintext", fg="red", relief="raised", font=FONT)
        self.plain_label.grid(row=0, column=0, padx=30, pady=40)
        self.plain_entry = tk.Entry(root, textvariable=self.plaintext, width=25, relief="solid",
                                    font=("comicsansns", 20, "normal"))
        self.plain_entry.grid(row=0, column=1, padx=20)
        self.encrypt_button = tk.Button(root, text="Encrypt", command=self.encrypt_callback, relief="solid",
                                        font=FONT)
        self.encrypt_button.grid(row=0, column=2, padx=10)
        self.plain_clear = tk.Button(root, text="Clear", command=lambda: self.clear('plain'), relief="solid",
                                     font=FONT)
        self.plain_clear.grid(row=0, column=3, padx=10)

        # Key controls
        self.key_label = tk.Label(root, text="Key", relief="raised", font=FONT)
        self.key_label.grid(row=1, column=0, padx=20, pady=30)
        self.key_entry = tk.Entry(root, textvariable=self.key, relief="solid", width=5,
                                  font=("comicsansns", 20, "normal"))
        self.key_entry.grid(row=1, column=1, sticky=tk.W, padx=20)

        # Ciphertext controls
        self.cipher_label = tk.Label(root, text="Ciphertext", relief="raised", fg="red", font=FONT)
        self.cipher_label.grid(row=2, column=0, padx=20, pady=30)
        self.cipher_entry = tk.Entry(root, textvariable=self.ciphertext, relief="solid", width=25,
                                     font=("comicsansns", 20, "normal"))
        self.cipher_entry.grid(row=2, column=1, padx=20)
        self.decrypt_button = tk.Button(root, text="Decrypt", command=self.decrypt_callback, relief="solid",
                                        font=FONT)
        self.decrypt_button.grid(row=2, column=2, padx=10)
        self.cipher_clear = tk.Button(root, text="Clear", command=lambda: self.clear('cipher'), relief="solid",
                                      font=FONT)
        self.cipher_clear.grid(row=2, column=3, padx=10)

    def clear(self, str_val):
        if str_val == 'cipher':
            self.cipher_entry.delete(0, 'end')
        elif str_val == 'plain':
            self.plain_entry.delete(0, 'end')

    def get_key(self):
        try:
            key_val = self.key.get()
            return key_val
        except tk.TclError:
            pass

    def encrypt_callback(self):
        key = self.get_key()
        ciphertext = self.encrypt(self.plain_entry.get(), key)
        self.cipher_entry.delete(0, tk.END)
        self.cipher_entry.insert(0, ciphertext)

    def decrypt_callback(self):
        key = self.get_key()
        plaintext = self.decrypt(self.cipher_entry.get(), key)
        self.plain_entry.delete(0, tk.END)
        self.plain_entry.insert(0, plaintext)

    def encrypt(self, plaintext, key):
        ciphertext = ""
        for char in plaintext.upper():
            if char.isalpha():
                ciphertext += chr((ord(char) + key - 65) % 26 + 65) 
            else:
                ciphertext += char
        return ciphertext

    def decrypt(self, ciphertext, key):
        plaintext = ""
        for char in ciphertext.upper():
            if char.isalpha():
                plaintext += chr((ord(char) - key - 65) % 26 + 65)
            else:
                plaintext += char
        return plaintext
   
##_________________________________FILE_______________________________________________##


class CaesarCipherApp():
    def __init__(self):
        #super().__init__()
        root.title("Caesar Cipher File Encryption/Decryption")
        root.geometry("900x500")
        root.minsize(300,100)
        root.maxsize(900,500)
        self.image = Image.open("D:\daulat\decryption.jpg")
        self.photo = ImageTk.PhotoImage(self.image)

        img_label = tk.Label(image=self.photo)
        img_label.place(x=0, y=0)

        

        self.input_file_label = tk.Label(root,font=("comicsansms",15,"bold"), text="Input File:")
        self.input_file_label.pack(pady=5)

        self.input_file_entry = tk.Entry(root, font=("comicsansms",15,"bold"),width=30)
        self.input_file_entry.pack(pady=5)

        self.browse_button = tk.Button(root, text="Browse",font=("comicsansms",15,"bold"), command=self.browse_file)
        self.browse_button.pack(pady=5)

        self.output_file_label = tk.Label(root, text="Output File:",font=("comicsansms",15,"bold"))
        self.output_file_label.pack(pady=5)

        self.output_file_entry = tk.Entry(root,font=("comicsansms",15,"bold"), width=30)
        self.output_file_entry.pack(pady=5)

        self.key_label = tk.Label(root, text="Encryption/Decryption Key:",font=("comicsansms",15,"bold"))
        self.key_label.pack(pady=5)

        self.key_entry = tk.Entry(root,font=("comicsansms",15,"bold"))
        self.key_entry.pack(pady=5)

        self.encrypt_button = tk.Button(root, text="Encrypt",font=("comicsansms",15,"bold"), command=self.encrypt)
        self.encrypt_button.pack(pady=5)

        self.decrypt_button = tk.Button(root, text="Decrypt", font=("comicsansms",15,"bold"),command=self.decrypt)
        self.decrypt_button.pack(pady=5)

        self.result_label = tk.Label(root,font=("comicsansms",20,"bold"), text="", fg="green")
        self.result_label.pack(pady=5)
        
    def browse_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if file_path:
            self.input_file_entry.delete(0)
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



#________________________IMAGE__________________________#
class ImageEncryptionApp():
    def __init__(self):
        #super().__init__()
        root.title("Image Encryption & Decryption (Caesar Cipher)")
        root.geometry("1100x600")
        root.minsize(800, 100)
        root.maxsize(900, 500)
        self.image = Image.open("D:\daulat\decryption.jpg")
        self.photo = ImageTk.PhotoImage(self.image)

        img_label = tk.Label(image=self.photo)
        img_label.place(x=0, y=0)
        
        self.create_widgets()
        

    def create_widgets(self):
        # Input File Label
        
        
        input_label = Label(root, text="Select Input Image:",font=("comicsansms",15,"bold"))
        input_label.pack(pady=5)

        self.input_file_label = Label(root, text="",font=("comicsansms",15,"bold"))
        self.input_file_label.pack(pady=5)

        input_button = Button(root, text="Browse",font=("comicsansms",15,"bold"), command=self.browse_input_file)
        input_button.pack(pady=5)

        # Output File Label
        output_label = Label(root, text="Select Output Image:",font=("comicsansms",15,"bold"))
        output_label.pack(pady=5)

        self.output_file_label = Label(root, text="",font=("comicsansms",15,"bold"))
        self.output_file_label.pack(pady=5)

        output_button = Button(root, text="Browse",font=("comicsansms",15,"bold"), command=self.browse_output_file)
        output_button.pack(pady=5)

        # Encryption Key Entry
        key_label = Label(root, text="Enter Encryption/Decryption Key:",font=("comicsansms",15,"bold"))
        key_label.pack(pady=5)

        self.key_entry = Entry(root,font=("comicsansms",15,"bold"))
        self.key_entry.pack(pady=5)

        # Encryption and Decryption Buttons
        encrypt_button = Button(root, text="Encrypt Image",font=("comicsansms",15,"bold"), command=self.encrypt_image)
        encrypt_button.pack(pady=5)

        decrypt_button =Button(root, text="Decrypt Image",font=("comicsansms",15,"bold"), command=self.decrypt_image)
        decrypt_button.pack(pady=5)

        
        # Result Label
        self.result_label = Label(root, text="")
        self.result_label.pack()
        
        

    def browse_input_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")])
        self.input_file_label.config(text=file_path)

    def browse_output_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")])
        self.output_file_label.config(text=file_path)

    def encrypt_image(self):
        input_path = self.input_file_label.cget("text")
        output_path = self.output_file_label.cget("text")
        key = int(self.key_entry.get())

        self.process_image(input_path, output_path, key, "Encrypt")
        self.result_label.config(text="Image encrypted successfully!")

    def decrypt_image(self):
        input_path = self.input_file_label.cget("text")
        output_path = self.output_file_label.cget("text")
        key = int(self.key_entry.get())

        self.process_image(input_path, output_path, key, "Decrypt")
        self.result_label.config(text="Image decrypted successfully!")

    def process_image(self, input_path, output_path, key, mode):
        image = Image.open(input_path)
        pixels = list(image.getdata())
        processed_pixels = []

        for pixel in pixels:
            r, g, b = pixel
            r = (r + key) % 256 if mode == "Encrypt" else (r - key) % 256
            g = (g + key) % 256 if mode == "Encrypt" else (g - key) % 256
            b = (b + key) % 256 if mode == "Encrypt" else (b - key) % 256
            processed_pixels.append((r, g, b))

        processed_image = Image.new(image.mode, image.size)
        processed_image.putdata(processed_pixels)
        processed_image.save(output_path)


    
msg_button=Button(padx = 16, pady = 8, bd = 16, fg = "black",
						font = ('arial', 16, 'bold'), width = 10,
					text = "Show Message", bg = "powder blue",command=CaesarCipherGUI)
msg_button.place(x=50,y=170)

file_button=Button( padx = 16, pady = 8, bd = 16,
				fg = "black", font = ('arial', 16, 'bold'),
					width = 10, text = " Show file", bg = "red",
				command=CaesarCipherApp)
file_button.place(x=50,y=270)

image_button=Button( padx = 16, pady = 8, bd = 16,
				fg = "black", font = ('arial', 16, 'bold'),
					width = 10, text = " Show Image", bg = "skyblue",
				command=ImageEncryptionApp)
image_button.place(x=50,y=370)





root.mainloop()
