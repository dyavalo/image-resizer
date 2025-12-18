from PIL import Image
import os

input_dir = 'input'
output_dir = 'output'
new_size = (800, 600)  # change if you want

if not os.path.exists(output_dir):
    os.mkdir(output_dir)

for filename in os.listdir(input_dir):
    if filename.endswith(('.png', '.jpg', '.jpeg')):
        img = Image.open(os.path.join(input_dir, filename))
        img = img.resize(new_size)
        img.save(os.path.join(output_dir, filename))
        print("resized", filename)
print("done")
