import tkinter as tk
from PIL import Image, ImageTk

class CaesarCipherGUI:
    def __init__(self, master):
        self.master = master
        master.title("Caesar Cipher GUI")
        self.plaintext = tk.StringVar(master, value="")
        self.ciphertext = tk.StringVar(master, value="")
        self.key = tk.IntVar(master)

        self.create_widgets()

    def create_widgets(self):
        FONT = ("comicsansns", 20, "bold")

        self.master.geometry("900x500")
        self.master.minsize(300, 100)
        self.master.maxsize(900, 600)
        self.master.title('ENCRYPTION AND DECRYPTION')

        self.master.image = Image.open("D:\daulat\decryption.jpg")
        self.master.photo = ImageTk.PhotoImage(self.master.image)

        img_label = tk.Label(image=self.master.photo)
        img_label.place(x=0, y=0)

        # Plaintext controls
        self.plain_label = tk.Label(self.master, text="Plaintext", fg="red", relief="raised", font=FONT)
        self.plain_label.grid(row=0, column=0, padx=30, pady=40)
        self.plain_entry = tk.Entry(self.master, textvariable=self.plaintext, width=25, relief="solid",
                                    font=("comicsansns", 20, "normal"))
        self.plain_entry.grid(row=0, column=1, padx=20)
        self.encrypt_button = tk.Button(self.master, text="Encrypt", command=self.encrypt_callback, relief="solid",
                                        font=FONT)
        self.encrypt_button.grid(row=0, column=2, padx=10)
        self.plain_clear = tk.Button(self.master, text="Clear", command=lambda: self.clear('plain'), relief="solid",
                                     font=FONT)
        self.plain_clear.grid(row=0, column=3, padx=10)

        # Key controls
        self.key_label = tk.Label(self.master, text="Key", relief="raised", font=FONT)
        self.key_label.grid(row=1, column=0, padx=20, pady=30)
        self.key_entry = tk.Entry(self.master, textvariable=self.key, relief="solid", width=5,
                                  font=("comicsansns", 20, "normal"))
        self.key_entry.grid(row=1, column=1, sticky=tk.W, padx=20)

        # Ciphertext controls
        self.cipher_label = tk.Label(self.master, text="Ciphertext", relief="raised", fg="red", font=FONT)
        self.cipher_label.grid(row=2, column=0, padx=20, pady=30)
        self.cipher_entry = tk.Entry(self.master, textvariable=self.ciphertext, relief="solid", width=25,
                                     font=("comicsansns", 20, "normal"))
        self.cipher_entry.grid(row=2, column=1, padx=20)
        self.decrypt_button = tk.Button(self.master, text="Decrypt", command=self.decrypt_callback, relief="solid",
                                        font=FONT)
        self.decrypt_button.grid(row=2, column=2, padx=10)
        self.cipher_clear = tk.Button(self.master, text="Clear", command=lambda: self.clear('cipher'), relief="solid",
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

if __name__ == "__main__":
    root = tk.Tk()
    caesar = CaesarCipherGUI(root)
    root.mainloop()
