#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF Converter Tool - Convert Images to PDF
A simple and easy-to-use tool to convert images to a single PDF file
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import os
from typing import List, Optional
import threading

class PDFConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image to PDF Converter")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # List of selected images
        self.selected_images: List[str] = []
        
        # Setup styles
        self.setup_styles()
        
        # Create interface
        self.create_widgets()
        
    def setup_styles(self):
        """Setup interface styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Customize colors
        style.configure('Title.TLabel', 
                       font=('Arial', 16, 'bold'),
                       background='#f0f0f0',
                       foreground='#2c3e50')
        
        style.configure('Custom.TButton',
                       font=('Arial', 10, 'bold'),
                       padding=(10, 5))
        
    def create_widgets(self):
        """Create interface elements"""
        # Main title
        title_frame = tk.Frame(self.root, bg='#f0f0f0')
        title_frame.pack(fill='x', padx=20, pady=10)
        
        title_label = ttk.Label(title_frame, 
                               text="Image to PDF Converter",
                               style='Title.TLabel')
        title_label.pack()
        
        subtitle_label = ttk.Label(title_frame,
                                 text="Select images and convert them to a single PDF file",
                                 font=('Arial', 10),
                                 background='#f0f0f0',
                                 foreground='#7f8c8d')
        subtitle_label.pack(pady=(0, 10))
        
        # Main buttons frame
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(fill='x', padx=20, pady=10)
        
        # Select images button
        self.select_btn = ttk.Button(button_frame,
                                   text="📁 Select Images",
                                   command=self.select_images,
                                   style='Custom.TButton')
        self.select_btn.pack(side='left', padx=(0, 10))
        
        # Clear list button
        self.clear_btn = ttk.Button(button_frame,
                                  text="🗑️ Clear List",
                                  command=self.clear_images,
                                  style='Custom.TButton')
        self.clear_btn.pack(side='left', padx=(0, 10))
        
        # Convert button
        self.convert_btn = ttk.Button(button_frame,
                                    text="📄 Convert to PDF",
                                    command=self.convert_to_pdf,
                                    style='Custom.TButton')
        self.convert_btn.pack(side='right')
        
        # Images list frame
        list_frame = tk.LabelFrame(self.root, 
                                 text="Selected Images",
                                 font=('Arial', 10, 'bold'),
                                 bg='#f0f0f0',
                                 fg='#2c3e50')
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Images list with scrollbar
        list_container = tk.Frame(list_frame)
        list_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Listbox with Scrollbar
        scrollbar = ttk.Scrollbar(list_container)
        scrollbar.pack(side='right', fill='y')
        
        self.image_listbox = tk.Listbox(list_container,
                                      yscrollcommand=scrollbar.set,
                                      font=('Arial', 9),
                                      selectmode='extended',
                                      height=8)
        self.image_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.image_listbox.yview)
        
        # Bind events
        self.image_listbox.bind('<Double-Button-1>', self.preview_image)
        self.image_listbox.bind('<Delete>', self.remove_selected_images)
        
        # Additional info frame
        info_frame = tk.Frame(list_frame, bg='#f0f0f0')
        info_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        self.info_label = ttk.Label(info_frame,
                                  text="Tips: Double-click on an image to preview • Press Delete to remove selected images",
                                  font=('Arial', 8),
                                  background='#f0f0f0',
                                  foreground='#95a5a6')
        self.info_label.pack()
        
        # Progress bar
        self.progress_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.progress_frame.pack(fill='x', padx=20, pady=(0, 10))
        
        self.progress_var = tk.StringVar(value="Ready to use")
        self.status_label = ttk.Label(self.progress_frame,
                                    textvariable=self.progress_var,
                                    font=('Arial', 9),
                                    background='#f0f0f0')
        self.status_label.pack()
        
        self.progress_bar = ttk.Progressbar(self.progress_frame,
                                          mode='determinate',
                                          length=400)
        self.progress_bar.pack(pady=(5, 0))
        
        # Update button states
        self.update_button_states()
        
    def select_images(self):
        """Select images"""
        file_types = [
            ('Images', '*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp'),
            ('JPEG', '*.jpg *.jpeg'),
            ('PNG', '*.png'),
            ('BMP', '*.bmp'),
            ('GIF', '*.gif'),
            ('TIFF', '*.tiff'),
            ('WebP', '*.webp'),
            ('All files', '*.*')
        ]
        
        files = filedialog.askopenfilenames(
            title="Select Images to Convert",
            filetypes=file_types,
            initialdir=os.path.expanduser("~")
        )
        
        if files:
            # Add only new files
            new_files = [f for f in files if f not in self.selected_images]
            self.selected_images.extend(new_files)
            
            # Update list
            self.update_image_list()
            
            # Update status
            self.progress_var.set(f"Added {len(new_files)} new image(s)")
            
    def clear_images(self):
        """Clear images list"""
        if self.selected_images:
            result = messagebox.askyesno("Confirm", 
                                       "Do you want to clear all images from the list?")
            if result:
                self.selected_images.clear()
                self.update_image_list()
                self.progress_var.set("List cleared")
    
    def remove_selected_images(self, event=None):
        """Remove selected images from list"""
        selected_indices = self.image_listbox.curselection()
        if selected_indices:
            # Delete from back to front to avoid index changes
            for i in reversed(selected_indices):
                del self.selected_images[i]
            
            self.update_image_list()
            self.progress_var.set(f"Removed {len(selected_indices)} image(s)")
    
    def update_image_list(self):
        """Update images list in interface"""
        self.image_listbox.delete(0, tk.END)
        
        for i, image_path in enumerate(self.selected_images, 1):
            filename = os.path.basename(image_path)
            # Display image number and filename
            display_text = f"{i:02d}. {filename}"
            self.image_listbox.insert(tk.END, display_text)
        
        self.update_button_states()
    
    def update_button_states(self):
        """Update button states"""
        has_images = len(self.selected_images) > 0
        
        self.clear_btn.configure(state='normal' if has_images else 'disabled')
        self.convert_btn.configure(state='normal' if has_images else 'disabled')
    
    def preview_image(self, event=None):
        """Preview selected image"""
        selection = self.image_listbox.curselection()
        if not selection:
            return
        
        image_path = self.selected_images[selection[0]]
        
        try:
            # Create preview window
            preview_window = tk.Toplevel(self.root)
            preview_window.title(f"Preview: {os.path.basename(image_path)}")
            preview_window.geometry("600x500")
            preview_window.configure(bg='white')
            
            # Load and display image
            with Image.open(image_path) as img:
                # Resize image for preview
                img.thumbnail((550, 400), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                
                # Display image
                label = tk.Label(preview_window, image=photo, bg='white')
                label.image = photo  # Keep reference
                label.pack(pady=20)
                
                # Image info
                info_text = f"File: {os.path.basename(image_path)}\n"
                info_text += f"Path: {image_path}\n"
                info_text += f"Original size: {img.size[0]} × {img.size[1]} pixels"
                
                info_label = tk.Label(preview_window, 
                                    text=info_text,
                                    font=('Arial', 9),
                                    bg='white',
                                    justify='left')
                info_label.pack(pady=10)
                
        except Exception as e:
            messagebox.showerror("Error", f"Cannot display image:\n{str(e)}")
    
    def convert_to_pdf(self):
        """Convert images to PDF"""
        if not self.selected_images:
            messagebox.showwarning("Warning", "Please select images to convert first")
            return
        
        # Select PDF save location
        pdf_path = filedialog.asksaveasfilename(
            title="Save PDF File",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
            initialdir=os.path.expanduser("~")
        )
        
        if not pdf_path:
            return
        
        # Run conversion in separate thread
        thread = threading.Thread(target=self._convert_images_thread, 
                                args=(pdf_path,))
        thread.daemon = True
        thread.start()
    
    def _convert_images_thread(self, pdf_path: str):
        """Convert images in separate thread"""
        try:
            # Update UI
            self.root.after(0, lambda: self.progress_var.set("Converting..."))
            self.root.after(0, lambda: self.progress_bar.configure(value=0))
            
            # Convert images
            converted_images = []
            total_images = len(self.selected_images)
            
            for i, image_path in enumerate(self.selected_images):
                try:
                    # Update progress bar
                    progress = (i + 1) / total_images * 100
                    self.root.after(0, lambda p=progress: self.progress_bar.configure(value=p))
                    self.root.after(0, lambda i=i+1, t=total_images: 
                                  self.progress_var.set(f"Processing image {i} of {t}..."))
                    
                    # Open and convert image
                    with Image.open(image_path) as img:
                        # Convert to RGB if necessary
                        if img.mode != 'RGB':
                            img = img.convert('RGB')
                        
                        # Add image to list
                        converted_images.append(img.copy())
                        
                except Exception as e:
                    print(f"Error processing {image_path}: {e}")
                    continue
            
            if not converted_images:
                self.root.after(0, lambda: messagebox.showerror("Error", "No images were converted successfully"))
                return
            
            # Save PDF
            self.root.after(0, lambda: self.progress_var.set("Saving PDF file..."))
            
            try:
                # Save first image with other images
                first_image = converted_images[0]
                other_images = converted_images[1:] if len(converted_images) > 1 else []
                
                first_image.save(pdf_path, 
                               format='PDF',
                               save_all=True,
                               append_images=other_images,
                               resolution=100.0,
                               quality=95)
                
                # Success notification
                self.root.after(0, lambda: self.progress_var.set("Conversion successful!"))
                self.root.after(0, lambda: self.progress_bar.configure(value=100))
                self.root.after(0, lambda: messagebox.showinfo("Success", 
                                                             f"Successfully converted {len(converted_images)} image(s) to PDF!\n"
                                                             f"File saved at: {pdf_path}"))
                
            except Exception as save_error:
                self.root.after(0, lambda: messagebox.showerror("Save Error", 
                                                              f"Error saving PDF file:\n{str(save_error)}"))
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"An error occurred during conversion:\n{str(e)}"))
        finally:
            self.root.after(0, lambda: self.progress_bar.configure(value=0))
            self.root.after(0, lambda: self.progress_var.set("Ready to use"))

def main():
    """Run application"""
    root = tk.Tk()
    
    # Improve font
    try:
        root.option_add('*Font', 'Arial 10')
    except:
        pass
    
    app = PDFConverterApp(root)
    
    # Run application
    root.mainloop()

if __name__ == "__main__":
    main()
