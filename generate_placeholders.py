from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs("images", exist_ok=True)

items = [
    ("biryani.png", "Chicken Biryani"),
    ("kebab.png", "Beef Kebab"),
    ("samosa.png", "Samosa"),
    ("falafel.png", "Falafel Wrap"),
    ("lassi.png", "Mango Lassi")
]

for filename, label in items:
    img = Image.new("RGB", (600, 400), (230, 240, 230))
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("Arial.ttf", 36)
    except Exception:
        font = ImageFont.load_default()
    w, h = d.textsize(label, font=font)
    d.text(((600 - w) / 2, (400 - h) / 2), label, fill=(40, 40, 40), font=font)
    path = os.path.join("images", filename)
    img.save(path)
    print("Created:", path)
