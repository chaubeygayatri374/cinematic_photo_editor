import os
import tkinter as tk  
from tkinter import filedialog, messagebox
from PIL import Image, ImageFilter
def process_single():
    file_path=filedialog.askopenfilename(title="Select a single Photo", filetypes=[("Image Files","*.jpg*.png*.jpeg"),("Al Files","*.jpg*.png*.jpeg"),("All Files","*.*")])
    if file_path:
        try:
            img=Image.open(file_path)
            aesthetic_img=img.convert("L").filter(ImageFilter.GaussianBlur(radius=2))
            aesthetic_img.save("cinematic_single_post.jpg")
            aesthetic_img.show()
            messagebox.showinfo("Success","Single image processed!")
        except Exception:
            messagebox.showerror("Error","Could not process this image.")

def process_bulk():
    input_folder=filedialog.askdirectory(title="Select Folder for Bulk Edit")

    if input_folder:
        try:
            output_folder=os.path.join(input_folder,"Edited_photos")
            if not os.path.exists(output_folder):
                os.makedirs(output_folder)
            for filename in os.listdir(input_folder):
                if filename.lower().endswith(('.jpg','.png','.jpeg')):
                    image_path=os.path.join(input_folder,filename)
                    img=Image.open(image_path)
                    aesthetic_img=img.convert("L").filter(ImageFilter.GaussianBlur(radius=2))
                    save_path=os.path.join(output_folder,f"edited_{filename}")
                    aesthetic_img.save(save_path)
                    messagebox.showinfo("Bulk Sccess",f"All photo processed and saved in:\n{output_folder}")
        except Exception:
            messagebox.showerror("Error","Somthing went wrong during bulk processing....")

root=tk.Tk()
root.title("Aesthetic Content Studio Pro")
root.geometry("450x300")

title_lable=tk.Label(root,text="Ultimate Image Processor", font=("Arial",18,"bold"))
title_lable.pack(pady=20)
single_button=tk.Button(root,text="1.process Single Photo",bg="purple",fg="white",font=("Arial",12,"bold"),width=25, command=process_single)
single_button.pack(pady=10)

bulk_button=tk.Button(root,text="2.Process Entire Folder", bg="blue",fg="white",font=("Arial",12,"bold"),width=25, command=process_bulk)
bulk_button.pack(pady=10)
root.mainloop()