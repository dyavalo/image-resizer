from PIL import Image
import os

def resize_image(input_path, output_path, size=(800, 600), quality=85):
    try:
        img = Image.open(input_path)
        img = img.resize(size, Image.LANCZOS)  # High-quality resampling
        img.save(output_path, quality=quality)
        print(f"Resized {input_path} to {output_path}")
    except Exception as e:
        print(f"Error resizing {input_path}: {e}")

def batch_resize(input_dir, output_dir, size=(800, 600)):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    for filename in os.listdir(input_dir):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)
            resize_image(input_path, output_path, size)

if __name__ == "__main__":
    input_dir = input("Input directory: ")
    output_dir = input("Output directory: ")
    width = int(input("Width: "))
    height = int(input("Height: "))
    batch_resize(input_dir, output_dir, (width, height))
