from PIL import Image

img = Image.open("photo.jpg")
resized = img.resize((300, 300))
resized.save("small_photo.jpg")
