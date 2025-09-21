

# 🖼️ Image Labeling Tool

A simple **Tkinter-based Image Labeling Tool** for annotating images with points, rectangles, and circles.
This tool is designed to help researchers, students, and developers create labeled datasets for computer vision tasks like **object detection, segmentation, and classification**.

---

## ✨ Features

* 📂 **Load Images**: Select a folder and browse through `.jpg` or `.png` images.
* 🏷️ **Custom Labels**: Add or remove labels dynamically.
* 🎨 **Annotation Tools**:

  * Point (mark single locations)
  * Rectangle (bounding boxes)
  * Circle (region highlighting)
* 🔍 **Zoom In/Out** to adjust image view.
* 🖱️ **Interactive Canvas**: Draw annotations by clicking and dragging.
* 📜 **Annotation List**: View and delete annotations in a structured list.
* 💾 **Save Annotations**: Annotations are saved in `.json` format (one file per image).
* 🧹 **Clear Annotations**: Reset canvas and remove all annotations.
* ⚖️ **Responsive Canvas**: Maintains aspect ratio when resizing the window.

---

## 🚀 Usage

### Requirements

* Python 3.7+
* Tkinter (comes pre-installed with Python)
* Pillow (for image handling)

Install Pillow if missing:

```bash
pip install pillow
```

### Run the Tool

```bash
python image_labeling_tool.py
```

---

## 📂 Output Format

Annotations are saved as JSON files alongside each image:

```json
[
    {
        "label": "Seeds",
        "type": "rectangle",
        "coordinates": [100, 120, 300, 250],
        "id": 5
    },
    {
        "label": "leaves",
        "type": "circle",
        "coordinates": [150, 150, 200, 200],
        "id": 7
    }
]
```

* `label`: Assigned class label
* `type`: Annotation type (`point`, `rectangle`, `circle`)
* `coordinates`: Shape coordinates on the canvas
* `id`: Canvas object ID (internal use)

---

## 🛠️ Roadmap / Future Improvements

* Polygon annotation support
* Undo/Redo for annotations
* Export in COCO / Pascal VOC formats
* Multi-image annotation project saving

---

👉 This README gives clarity to users on **what the tool does, how to run it, and what the outputs look like**.


