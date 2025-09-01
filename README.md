# Image to PDF Converter

A simple and easy-to-use Python tool with a graphical user interface to convert images to a single PDF file.

## Features ✨

- **Easy User Interface**: Simple and clear graphical interface
- **Multiple Format Support**: Supports JPG, PNG, BMP, GIF, TIFF, WebP
- **Image Preview**: Double-click on any image to preview it
- **Image Ordering**: Can arrange images before conversion
- **Progress Bar**: Track conversion progress
- **Selective Deletion**: Delete specific images from the list
- **High Quality**: High-quality conversion with optimized compression

## Requirements 📋

- Python 3.7 or later
- Operating System: Windows, macOS, or Linux

## Installation 🚀

1. **Clone or download the project:**
   ```bash
   git clone https://github.com/adward2013/PDF-Converter
   cd PDF-Converter
   ```

2. **Install required libraries:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install libraries manually:
   ```bash
   pip install Pillow
   ```

## Usage 📖

### Running the Application

```bash
python pdf_converter.py
```

### Conversion Steps

1. **Select Images:**
   - Click on "📁 Select Images" button
   - Choose the images you want to convert (you can select multiple images at once)
   - Images will appear in the numbered list

2. **Preview Images (Optional):**
   - Double-click on any image in the list to preview it
   - A separate window will open showing the image and its information

3. **Manage List:**
   - To delete specific images: select them and press Delete
   - To clear the entire list: click "🗑️ Clear List"

4. **Conversion:**
   - Click on "📄 Convert to PDF" button
   - Choose where to save the PDF file
   - Wait for the conversion to complete

## Libraries Used 📚

- **Tkinter**: Graphical user interface (built-in with Python)
- **Pillow (PIL)**: Image processing and conversion
- **Threading**: Run conversion process in background

## Technical Features 🔧

- **Parallel Processing**: Conversion runs in a separate thread to prevent interface freezing
- **Encoding Support**: Handles all color modes for images
- **Smart Compression**: Balance between quality and file size
- **Error Handling**: Clear and helpful error messages

## Troubleshooting 🔍

### Common Issues and Solutions

1. **Pillow Installation Error:**
   ```bash
   pip install --upgrade pip
   pip install Pillow
   ```

2. **Font Display Issues:**
   - Ensure you have appropriate fonts installed
   - Try running the application with administrative privileges

3. **Image Not Displaying in Preview:**
   - Check if the image is not corrupted
   - Try converting the image to another format first

4. **Large PDF File Size:**
   - The tool uses automatic optimized compression
   - You can reduce image resolution before conversion if needed

## Development and Contributions 🤝

This project is open source and welcomes contributions:

- Add new features
- Improve the interface
- Fix bugs
- Enhance performance

## License 📄

This project is free for personal and commercial use.

## Contact and Support 📧

If you encounter any issues or have suggestions, please open an issue in the repository.

---

**Note:** Make sure you have Python 3.7+ installed on your system before running the application.

**Tips for Optimal Use:**
- Arrange images in the list as you want them in the PDF file
- Use preview to verify images before conversion
- Save PDF file in an easily accessible location
