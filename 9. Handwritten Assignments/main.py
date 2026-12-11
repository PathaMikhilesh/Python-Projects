
from PIL import Image, ImageDraw, ImageFont
import textwrap

# Get text from user
text = input("Enter the text to convert: ")

# Image settings
width = 1200
background_color = (255, 255, 255)
text_color = (0, 0, 138)

# Create image
img = Image.new("RGB", (width, 600), background_color)
draw = ImageDraw.Draw(img)

# Load handwriting font
font = ImageFont.truetype("Caveat-VariableFont_wght.ttf", 35)# Wrap text
lines = textwrap.wrap(text, width=45)

# Write text on image
x = 60
y = 50

for line in lines:
    draw.text((x, y), line, fill=text_color, font=font)
    y += 55

# Crop image to fit text
img = img.crop((0, 0, width, y + 50))

# Save image
img.save("demo.png")

print("Handwritten image generated successfully!")
print("End")
