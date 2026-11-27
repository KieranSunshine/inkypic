import logging, random
from frame.display import get_display
from pathlib import Path
from PIL import ImageOps, Image

logging.basicConfig(level=logging.INFO)

display = get_display()

PHOTOS = Path("./photos")
files = list(PHOTOS.glob("*.jpeg"))

img = Image.open(random.choice(files)).convert("RGB")
img = ImageOps.fit(img, display.resolution)

display.set_image(img)
display.show()


# img = ImageOps.