import logging, random
from frame.display import get_display
from pathlib import Path
from PIL import ImageOps, Image

logging.basicConfig(level=logging.INFO)

display = get_display()

BORDER_COLOR = (255, 255, 255)

PHOTOS = Path("./photos")
files = list(PHOTOS.glob("*.jpeg"))

img = Image.open(random.choice(files))
img = ImageOps.exif_transpose(img).convert("RGB")
img = ImageOps.pad(img, display.resolution, color=BORDER_COLOR)

display.set_image(img)
display.show()


# img = ImageOps.