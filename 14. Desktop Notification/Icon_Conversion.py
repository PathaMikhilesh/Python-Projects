
from PIL import Image

# Open PNG image
img = Image.open("Icon.png")

# Convert to ICO
img.save(
    "Icon.ico",
    format="ICO",
    sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
)

print("PNG successfully converted to ICO!")
