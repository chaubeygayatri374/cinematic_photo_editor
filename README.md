# cinematic_photo_editor
A python GUI application built with Tkinter and Pillow for applying custom aesthetic filters and automating bulk image processing.

## 📸 Aesthetic Content Studio Pro

I built this desktop app to make editing photos for social media a lot faster and easier. Instead of pulling pictures into heavy editing software one by one, this tool lets you quickly apply custom aesthetic filters to a single photo or automate an entire folder of images in seconds. 

## ✨ What it does
* Single Image Editor: Pick any photo, choose a vibe from the dropdown menu, and hit process. 
* Bulk Folder Processing: Select a folder with 50+ images, and the script will automatically edit all of them and safely save them into a brand new Edited_Photos folder.
* Custom Filters: Currently supports Cinematic Blur, High Contrast Drama, and Pencil Sketch.

## 🛠️ Built With
* Python 3 - The main engine.
* Tkinter - For the visual app window and file-picking pop-ups.
* Pillow (PIL) - To handle the actual image processing and pixel manipulation.
* OS Module - To navigate computer folders and auto-generate the output directories.

## 🚀 How to run it locally
1. Make sure you have Python installed on your machine.
2. Install the required image library by running this in your terminal:
   pip install Pillow
3. Run the main script:
   python master_app.py
4. Use the app interface to select your photos and let the code do the work!
