import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from tkinter import ttk
from PIL import Image, ImageTk
import os
import json

class ImageLabelingTool(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Image Labeling Tool")
        self.geometry("1000x700")
        self.images = []
        self.current_image = None
        self.annotations = []
        self.annotation_objects = {}  # Store canvas annotation objects by ID
        self.labels = ["Seeds", "leaves", "dice"]
        self.annotation_tool = None  # Tool selected: point, rectangle, circle
        self.start_x = None  # Start x coordinate for drawing
        self.start_y = None  # Start y coordinate for drawing
        self.current_annotation = None  # Current shape being drawn
        self.zoom_factor = 1.0  # Keep track of zoom level
        self.aspect_ratio = 4 / 3  # Aspect ratio for the canvas (width / height)
        self.image_path = None  # Initialize image path to None

        # GUI Components
        self.create_menu()
        self.create_widgets()

        # Bind the resize event to adjust canvas size
        self.bind("<Configure>", self.on_resize)

    def create_menu(self):
        # Menu bar
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Select Folder", command=self.select_folder)
        file_menu.add_command(label="Save Annotations", command=self.save_annotations)
        file_menu.add_command(label="Exit", command=self.quit)

        # Label menu
        label_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Labels", menu=label_menu)
        label_menu.add_command(label="Add Label", command=self.add_label)
        label_menu.add_command(label="Remove Label", command=self.remove_label)

    def create_widgets(self):
        # Frame for image list and labels
        left_frame = tk.Frame(self)
        left_frame.pack(side=tk.LEFT, fill=tk.Y)

        # Listbox for image files
        self.image_listbox = tk.Listbox(left_frame, selectmode=tk.SINGLE, height=30)
        self.image_listbox.pack(side=tk.TOP, fill=tk.Y, expand=True)
        self.image_listbox.bind("<<ListboxSelect>>", self.on_image_select)

        # Listbox for labels
        self.label_listbox = tk.Listbox(left_frame, selectmode=tk.SINGLE, height=10)
        self.label_listbox.pack(side=tk.BOTTOM, fill=tk.Y)
        self.update_label_listbox()

        # Frame for zoom buttons and annotation tools
        tool_frame = tk.Frame(self)
        tool_frame.pack(side=tk.TOP, pady=10, fill=tk.X)

        # Zoom buttons
        zoom_in_btn = tk.Button(tool_frame, text="+", command=self.zoom_in)
        zoom_in_btn.pack(side=tk.LEFT)

        zoom_out_btn = tk.Button(tool_frame, text="-", command=self.zoom_out)
        zoom_out_btn.pack(side=tk.LEFT)

        # Annotation tool buttons
        tk.Button(tool_frame, text="Point", command=self.set_point_tool).pack(side=tk.LEFT)
        tk.Button(tool_frame, text="Rectangle", command=self.set_rectangle_tool).pack(side=tk.LEFT)
        tk.Button(tool_frame, text="Circle", command=self.set_circle_tool).pack(side=tk.LEFT)

        # Canvas for image and annotations
        self.canvas = tk.Canvas(self, bg="gray")
        self.canvas.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<B1-Motion>", self.on_canvas_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_canvas_release)

        # Frame for annotation list, delete button, and clear button
        right_frame = tk.Frame(self, width=30)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Listbox for annotations
        self.annotation_listbox = tk.Listbox(right_frame, selectmode=tk.SINGLE, height=30, width=30)
        self.annotation_listbox.pack(side=tk.TOP, fill=tk.Y, expand=True)

        # Button to delete selected annotation
        delete_btn = tk.Button(right_frame, text="Delete Annotation", command=self.delete_annotation)
        delete_btn.pack(side=tk.BOTTOM, pady=5)

        # Button to clear canvas and annotation list
        clear_btn = tk.Button(right_frame, text="Clear", command=self.clear_all)
        clear_btn.pack(side=tk.BOTTOM, pady=5)

    def on_resize(self, event):
        # Adjust canvas size while maintaining aspect ratio
        width = self.winfo_width() - 400  # Adjust based on side frame width
        height = int(width / self.aspect_ratio)
        self.canvas.config(width=width, height=height)
        if self.image_path:  # Ensure an image is loaded before redisplaying
            self.display_image(self.image_path)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.load_images(folder)

    def load_images(self, folder):
        self.images = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith((".jpg", ".png"))]
        self.image_listbox.delete(0, tk.END)
        for img in self.images:
            self.image_listbox.insert(tk.END, os.path.basename(img))

    def on_image_select(self, event):
        selected_index = self.image_listbox.curselection()
        if selected_index:
            img_path = self.images[selected_index[0]]
            self.display_image(img_path)

    def display_image(self, img_path):
        self.image_path = img_path
        img = Image.open(img_path)
        img = img.resize((int(self.canvas.winfo_width() * self.zoom_factor), int(self.canvas.winfo_height() * self.zoom_factor)), Image.LANCZOS)
        self.current_image = ImageTk.PhotoImage(img)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.current_image)
        self.canvas.config(scrollregion=self.canvas.bbox(tk.ALL))

    def update_label_listbox(self):
        self.label_listbox.delete(0, tk.END)
        for label in self.labels:
            self.label_listbox.insert(tk.END, label)

    def add_label(self):
        new_label = simpledialog.askstring("Add Label", "Enter new label:")
        if new_label and new_label not in self.labels:
            self.labels.append(new_label)
            self.update_label_listbox()

    def remove_label(self):
        selected_index = self.label_listbox.curselection()
        if selected_index:
            label = self.labels[selected_index[0]]
            self.labels.remove(label)
            self.update_label_listbox()

    def set_point_tool(self):
        self.annotation_tool = "point"
        messagebox.showinfo("Tool", "Point tool selected")

    def set_rectangle_tool(self):
        self.annotation_tool = "rectangle"
        messagebox.showinfo("Tool", "Rectangle tool selected")

    def set_circle_tool(self):
        self.annotation_tool = "circle"
        messagebox.showinfo("Tool", "Circle tool selected")

    def on_canvas_click(self, event):
        self.start_x = event.x
        self.start_y = event.y
        if self.annotation_tool == "point":
            # Draw a point
            annotation_id = self.canvas.create_oval(event.x - 2, event.y - 2, event.x + 2, event.y + 2, fill="red")
            annotation = {
                "label": self.get_selected_label(),
                "type": "point",
                "coordinates": (event.x, event.y),
                "id": annotation_id  # Store canvas ID
            }
            self.annotations.append(annotation)
            self.update_annotation_list()

    def on_canvas_drag(self, event):
        if self.annotation_tool in ("rectangle", "circle"):
            # Erase previous shape if it exists
            if self.current_annotation:
                self.canvas.delete(self.current_annotation)

            if self.annotation_tool == "rectangle":
                # Draw rectangle
                self.current_annotation = self.canvas.create_rectangle(self.start_x, self.start_y, event.x, event.y, outline="blue")
            elif self.annotation_tool == "circle":
                # Draw circle
                self.current_annotation = self.canvas.create_oval(self.start_x, self.start_y, event.x, event.y, outline="green")

    def on_canvas_release(self, event):
        if self.annotation_tool in ("rectangle", "circle"):
            # Save annotation when mouse button is released
            if self.annotation_tool == "rectangle":
                annotation_id = self.canvas.create_rectangle(self.start_x, self.start_y, event.x, event.y, outline="blue")
                annotation = {
                    "label": self.get_selected_label(),
                    "type": "rectangle",
                    "coordinates": (self.start_x, self.start_y, event.x, event.y),
                    "id": annotation_id  # Store canvas ID
                }
            elif self.annotation_tool == "circle":
                annotation_id = self.canvas.create_oval(self.start_x, self.start_y, event.x, event.y, outline="green")
                annotation = {
                    "label": self.get_selected_label(),
                    "type": "circle",
                    "coordinates": (self.start_x, self.start_y, event.x, event.y),
                    "id": annotation_id  # Store canvas ID
                }
            self.annotations.append(annotation)
            self.update_annotation_list()

            # Clear current annotation after finalizing
            self.current_annotation = None

    def get_selected_label(self):
        # Get the selected label from the listbox
        selected_index = self.label_listbox.curselection()
        if selected_index:
            return self.labels[selected_index[0]]
        return None

    def update_annotation_list(self):
        self.annotation_listbox.delete(0, tk.END)
        for annotation in self.annotations:
            self.annotation_listbox.insert(tk.END, f"{annotation['label']} - {annotation['type']} - {annotation['coordinates']}")

    def delete_annotation(self):
        selected_index = self.annotation_listbox.curselection()
        if selected_index:
            annotation_index = selected_index[0]
            if annotation_index < len(self.annotations):
                annotation = self.annotations[annotation_index]
                self.canvas.delete(annotation["id"])
                del self.annotations[annotation_index]
                self.update_annotation_list()

    def zoom_in(self):
        self.zoom_factor *= 1.2
        if self.image_path:
            self.display_image(self.image_path)  # Redisplay image with new zoom factor

    def zoom_out(self):
        self.zoom_factor /= 1.2
        if self.image_path:
            self.display_image(self.image_path)  # Redisplay image with new zoom factor

    def save_annotations(self):
        if not self.image_path:
            messagebox.showwarning("No Image", "No image loaded.")
            return
        
        annotations_path = self.image_path + ".json"
        with open(annotations_path, "w") as f:
            json.dump(self.annotations, f, indent=4)
        messagebox.showinfo("Saved", f"Annotations saved to {annotations_path}")

    def clear_all(self):
        self.canvas.delete("all")
        self.annotation_listbox.delete(0, tk.END)
        self.annotations = []

if __name__ == "__main__":
    app = ImageLabelingTool()
    app.mainloop()
