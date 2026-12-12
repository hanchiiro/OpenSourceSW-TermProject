import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import base64
import os
import cv2

from scanner import (
    load_image,
    detect_document,
    perspective_transform,
    apply_scan_filters
)


class DocumentScanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Document Scanner")
        self.root.geometry("1100x720")

        self.results = {}

        toolbar = ttk.Frame(root, padding=15)
        toolbar.pack(fill="x")

        ttk.Button(
            toolbar,
            text="Open Image",
            command=self.open_image
        ).pack(side="left", padx=5)

        self.mode = ttk.Combobox(
            toolbar,
            values=[
                "Document Detection",
                "Original Color",
                "Grayscale",
                "Enhanced",
                "Black and White"
            ],
            state="readonly",
            width=25
        )

        self.mode.set("Black and White")
        self.mode.pack(side="left", padx=10)

        self.mode.bind(
            "<<ComboboxSelected>>",
            self.update_result
        )

        ttk.Button(
            toolbar,
            text="Save Image",
            command=self.save_image
        ).pack(side="left", padx=5)

        panel = ttk.Frame(root, padding=10)
        panel.pack(fill="both", expand=True)

        left = ttk.LabelFrame(
            panel, text="Original Image", padding=10
        )
        left.pack(side="left", fill="both", expand=True)

        right = ttk.LabelFrame(
            panel, text="Scanned Document", padding=10
        )
        right.pack(side="right", fill="both", expand=True)

        self.original_label = ttk.Label(left)
        self.original_label.pack(expand=True)

        self.result_label = ttk.Label(right)
        self.result_label.pack(expand=True)

        self.status = tk.StringVar(
            value="Please select an image."
        )

        ttk.Label(
            root,
            textvariable=self.status,
            padding=10
        ).pack(fill="x")

    def show_image(self, image, label):
        h, w = image.shape[:2]
        scale = min(480 / w, 550 / h, 1.0)

        preview = cv2.resize(
            image,
            (max(1, int(w * scale)),
             max(1, int(h * scale)))
        )

        success, encoded = cv2.imencode(".png", preview)

        if not success:
            return

        data = base64.b64encode(encoded.tobytes())
        photo = tk.PhotoImage(data=data)

        label.configure(image=photo)
        label.image = photo

    def open_image(self):
        path = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp *.webp"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        self.results.clear()

        self.original_label.configure(image="")
        self.original_label.image = None

        self.result_label.configure(image="")
        self.result_label.image = None

        try:
            image = load_image(path)

            self.show_image(image, self.original_label)

            document = detect_document(image)

            if document is None:
                self.status.set("Document not detected.")

                messagebox.showwarning(
                    "Warning",
                    "Document not detected."
                )

                return

            detected = image.copy()

            cv2.polylines(
                detected,
                [document.astype("int32")],
                True,
                (0, 255, 0),
                5
            )

            scanned = perspective_transform(
                image, document
            )

            gray, enhanced, binary = apply_scan_filters(
                scanned
            )

            self.results = {
                "Document Detection": detected,
                "Original Color": scanned,
                "Grayscale": gray,
                "Enhanced": enhanced,
                "Black and White": binary
            }

            self.update_result()

            self.status.set(
                "Document scanned successfully."
            )

        except Exception as error:
            self.status.set("An error occurred.")
            messagebox.showerror("Error", str(error))

    def update_result(self, event=None):
        selected = self.mode.get()

        if selected in self.results:
            self.show_image(
                self.results[selected],
                self.result_label
            )

    def save_image(self):
        selected = self.mode.get()

        if selected not in self.results:
            messagebox.showwarning(
                "Warning",
                "Please scan an image first."
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            initialfile="scanned_document.png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg *.jpeg")
            ]
        )

        if not path:
            return

        try:
            extension = os.path.splitext(path)[1].lower()

            if extension not in (".png", ".jpg", ".jpeg"):
                raise ValueError("Unsupported file format.")

            image = self.results[selected]

            success, encoded = cv2.imencode(
                extension, image
            )

            if not success:
                raise ValueError("Failed to encode image.")

            encoded.tofile(path)

            self.status.set("Image saved successfully.")

            messagebox.showinfo(
                "Success",
                "Image saved successfully."
            )

        except Exception as error:
            self.status.set("Failed to save image.")
            messagebox.showerror("Error", str(error))


if __name__ == "__main__":
    root = tk.Tk()
    app = DocumentScanner(root)
    root.mainloop()