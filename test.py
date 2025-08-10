from PIL import Image

# Create or open an image
img = Image.open("/Users/michaelli/Downloads/a.png").convert("RGB")  # Ensure it's RGB

# Save as a new file
img.save("output.jpg")  # Can use .png, .jpg, etc.