import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk, ImageOps

class PhotoFrameApp:
    def __init__(self, root):  # ✅ fixed "__init__"
        self.root = root
        self.root.title("Photo Frame App")
        self.root.geometry("700x600")
        self.root.configure(bg='white')

        # Frame for photo
        self.photo_frame = tk.Frame(root, bd=5, relief=tk.RIDGE, bg="black")
        self.photo_frame.pack(pady=20)

        # Label to display the image
        self.image_label = tk.Label(self.photo_frame, bg='white')
        self.image_label.pack()

        # Button to load the image
        load_button = tk.Button(
            root,
            text="Upload & Frame Image",
            command=self.load_image,
            font=("Arial", 14),
            bg="#4CAF50",
            fg="white"
        )
        load_button.pack(pady=10)

    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")]
        )
        if file_path:
            # Open the image
            img = Image.open(file_path)

            # Resize the image to fit in the frame
            img.thumbnail((500, 400))

            # Add a black border (frame) around the image
            framed_img = ImageOps.expand(img, border=20, fill='black')

            # Convert to ImageTk
            self.photo = ImageTk.PhotoImage(framed_img)

            # Display the image
            self.image_label.config(image=self.photo)
            self.image_label.image = self.photo  # Prevent garbage collection

if __name__ == "__main__":
    root = tk.Tk()
    app = PhotoFrameApp(root)
    root.mainloop()
