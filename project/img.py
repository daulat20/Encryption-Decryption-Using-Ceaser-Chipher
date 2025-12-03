import tkinter as tk
from tkinter import filedialog
from PIL import Image

class ImageEncryptionApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Image Encryption & Decryption (Caesar Cipher)")
        self.create_widgets()

    def create_widgets(self):
        # Input File Label
        input_label = tk.Label(self, text="Select Input Image:")
        input_label.pack()

        self.input_file_label = tk.Label(self, text="")
        self.input_file_label.pack()

        input_button = tk.Button(self, text="Browse", command=self.browse_input_file)
        input_button.pack()

        # Output File Label
        output_label = tk.Label(self, text="Select Output Image:")
        output_label.pack()

        self.output_file_label = tk.Label(self, text="")
        self.output_file_label.pack()

        output_button = tk.Button(self, text="Browse", command=self.browse_output_file)
        output_button.pack()

        # Encryption Key Entry
        key_label = tk.Label(self, text="Enter Encryption/Decryption Key:")
        key_label.pack()

        self.key_entry = tk.Entry(self)
        self.key_entry.pack()

        # Encryption and Decryption Buttons
        encrypt_button = tk.Button(self, text="Encrypt Image", command=self.encrypt_image)
        encrypt_button.pack()

        decrypt_button = tk.Button(self, text="Decrypt Image", command=self.decrypt_image)
        decrypt_button.pack()

        # Result Label
        self.result_label = tk.Label(self, text="")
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

if __name__ == "__main__":
    app = ImageEncryptionApp()
    app.mainloop()
