import logging, random, time, os
from frame.display import get_display
from pathlib import Path
from PIL import ImageOps, Image

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger("inkypic-display")

DATA = Path(os.environ.get("FRAME_DATA", "/var/lib/inkypic"))
PHOTOS = DATA / "photos"
EXTENSIONS = { ".jpg", ".jpeg", ".png"}
BORDER_COLOR = (255, 255, 255)
INTERVAL_SECONDS = 60 * 60

def prepare_image(path, size):
    img = Image.open(path, formats=["JPEG", "PNG"])
    img = ImageOps.exif_transpose(img).convert("RGB")
    return ImageOps.pad(img, size, color=BORDER_COLOR)

def pick_photo():
    files = [p for p in PHOTOS.iterdir() if p.suffix.lower() in EXTENSIONS]
    return random.choice(files) if files else None

def main():
    display = get_display()
    log.info("Display resolution: %s", display.resolution)

    while True:
        path = pick_photo()
        if path is None:
            log.warning("No photos in %s", path.name)
        else:
            try:
                log.info("Showing %s", path.name)
                img = prepare_image(path, display.resolution)
                display.set_image(img, saturation=0.6)
                display.show()
                log.info("Refresh done")
            except Exception:
                log.exception("Failed to show %s", path.name)

        time.sleep(INTERVAL_SECONDS)

if __name__ == "__main__":
    main()