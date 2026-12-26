import os
import shutil
import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk

# ----------------------------
# Detect Streak using Canny + Hough Transform
# ----------------------------
def detect_streak(image_path):

    # Read image
    image = cv2.imread(image_path)

    if image is None:
        return False

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Remove salt-and-pepper noise while preserving lines
    gray = cv2.medianBlur(gray, 5)

    # Remove tiny star-like structures
    kernel = np.ones((3, 3), np.uint8)
    gray = cv2.morphologyEx(gray, cv2.MORPH_OPEN, kernel)

    # Detect edges
    edges = cv2.Canny(gray, 40, 120)

    # Detect line segments
    lines = cv2.HoughLinesP(
        edges,
        rho=1,
        theta=np.pi / 180,
        threshold=25,
        minLineLength=80,
        maxLineGap=15
    )

    if lines is None:
        return False

    # Flatten output for compatibility
    lines = np.array(lines).reshape(-1, 4)

    # Check every detected line
    for x1, y1, x2, y2 in lines:

        length = np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

        # Ignore short detections
        if length < 120:
            continue

        # One long line is enough
        return True

    return False
# ----------------------------
# Browse Folder
# ----------------------------
def browse_folder():
    folder = filedialog.askdirectory()

    if folder:
        folder_path.set(folder)


# ----------------------------
# Process Images
# ----------------------------
def process_images():

    input_folder = folder_path.get()

    if input_folder == "":
        messagebox.showerror("Error", "Please select a folder.")
        return

    streak_folder = os.path.join(input_folder, "Streak")
    no_streak_folder = os.path.join(input_folder, "No_Streak")

    os.makedirs(streak_folder, exist_ok=True)
    os.makedirs(no_streak_folder, exist_ok=True)

    image_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff")

    image_list = []

    for file in os.listdir(input_folder):
        if file.lower().endswith(image_extensions):
            image_list.append(file)

    total = len(image_list)

    if total == 0:
        messagebox.showinfo("Info", "No images found.")
        return

    progress["maximum"] = total

    streak_count = 0
    normal_count = 0

    for i, file in enumerate(image_list):

        full_path = os.path.join(input_folder, file)

        status_label.config(text=f"Processing : {file}")

        root.update_idletasks()

        if detect_streak(full_path):

            shutil.copy(full_path, os.path.join(streak_folder, file))
            streak_count += 1

        else:

            shutil.copy(full_path, os.path.join(no_streak_folder, file))
            normal_count += 1

        progress["value"] = i + 1
        percent.set(f"{int((i + 1) / total * 100)} %")

        root.update_idletasks()

    messagebox.showinfo(
        "Completed",
        f"Processing Finished\n\n"
        f"Streak Images : {streak_count}\n"
        f"No Streak Images : {normal_count}"
    )

    status_label.config(text="Finished")


# ----------------------------
# GUI
# ----------------------------
root = tk.Tk()

root.title("Sky Image Streak Classifier")

# Full screen on Windows
root.state("zoomed")

# Background color
root.configure(bg="#EAF2F8")

folder_path = tk.StringVar()

percent = tk.StringVar()
percent.set("0 %")

title = tk.Label(
    root,
    text="SKY IMAGE STREAK CLASSIFIER",
    font=("Arial", 28, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)

title.pack(pady=25)

frame = tk.Frame(root)
frame.pack(pady=10)

entry = tk.Entry(
    frame,
    width=50,
    textvariable=folder_path
)

entry.grid(row=0, column=0, padx=5)

browse_btn = tk.Button(
    frame,
    text="Browse",
    command=browse_folder
)

browse_btn.grid(row=0, column=1)

start_btn = tk.Button(
    root,
    text="Start Processing",
    bg="green",
    fg="white",
    font=("Arial", 12),
    command=process_images
)

start_btn.pack(pady=15)

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=450,
    mode="determinate"
)

progress.pack()

percent_label = tk.Label(
    root,
    textvariable=percent,
    font=("Arial", 12)
)

percent_label.pack()

status_label = tk.Label(
    root,
    text="Waiting...",
    font=("Arial", 11)
)

status_label.pack(pady=15)

root.mainloop()