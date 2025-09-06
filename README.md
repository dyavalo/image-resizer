# Image Resizer Tool

A Python script for resizing individual or batch images using the Pillow library. This project demonstrates image processing, file handling, and command-line arguments—great for media-related portfolio entries.

## Features
- Resize single images or entire folders (batch mode).
- Customizable output size and quality.
- Custom width and height input via prompts.
- Supports common formats: JPG, JPEG, PNG.
- Error handling for invalid files or paths.
- High-quality resampling with LANCZOS filter.

## Tech Stack
- Python 3.x
- Pillow library for image manipulation (install via `pip install pillow`).

## Installation
1. Clone the repository: git clone https://github.com/yourusername/image-resizer.git
2. Navigate to the project directory: cd image-resizer
3. Install dependencies: pip install pillow
   
## Usage
1. Prepare input: Create an "input" folder with images (e.g., .jpg files). The script will create an "output" folder if needed.
2. Run the script: python resizer.py
3. Follow prompts:
- Input directory: e.g., "input/"
- Output directory: e.g., "output/"
- Width: e.g., 800
- Height: e.g., 600
4. The script resizes all supported images and prints confirmation.
5. For single images: Modify the script to call `resize_image(input_path, output_path, size)` directly, e.g.: resize_image("input/myimage.jpg", "output/resized.jpg", (800, 600))
  6. Example output:
  Resized input/myimage.jpg to output/myimage.jpg
