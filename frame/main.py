import logging, random
from frame.display import get_display
from pathlib import Path
from PIL import ImageOps, Image

logging.basicConfig(level=logging.INFO)

display = get_display()

BORDER_COLOR = (255, 255, 255)

PHOTOS = Path("./photos")

def prepare_image(path, size):
    img = Image.open(path)
    img = ImageOps.exif_transpose(img).convert("RGB")
    return ImageOps.pad(img, size, color=BORDER_COLOR)

def pick_photo():
    files = list(PHOTOS.glob("*.jpeg"))
    return random.choice(files)

def main():
    display = get_display()
    path = pick_photo()

    img = prepare_image(path, display.resolution)
    display.set_image(img)
    display.show()

if __name__ == "__main__":
    main()