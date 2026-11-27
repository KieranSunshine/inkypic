import os
import logging
from PIL import Image

log = logging.getLogger(__name__)

def get_display():
    if os.environ.get("FRAME_MOCK"):
        return MockDisplay()

    from inky.auto import auto # type: ignore
    return auto()


class MockDisplay:
    resolution = (800, 480)

    def __init__(self, resolution=(800, 480)):
        self.resolution = resolution
        self.image = None

    def set_image(self, image, saturation=0.5):
        if image.size != self.resolution:
            raise ValueError(
                f"Image is {image.size}, display is {self.resolution}"
            )

        self.image = image
        log.info("set_image: %s, saturation=%s", image.size, saturation)

    def show(self):
        log.info("show: pretending to refresh the display")