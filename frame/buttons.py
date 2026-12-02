import os
from gpiozero import Button

def get_buttons():
    if os.environ.get("FRAME_MOCK"):
        return MockButtonManager()
    return ButtonManager()

class ButtonManager:
    def __init__(self):
        self.buttons = {
            "A": Button(pin=5, pull_up=True),
            "B": Button(pin=6, pull_up=True),
            "C": Button(pin=16, pull_up=True),
            "D": Button(pin=24, pull_up=True),
        }

    def depressed(self):
        return [label for label, button in self.buttons.items() if button.is_pressed]

class MockButtonManager:
    def depressed(self):
        return []