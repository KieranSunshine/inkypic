import os
from gpiozero import Button

def get_buttons():
    if os.environ.get("FRAME_MOCK"):
        return MockButtonManager()
    return ButtonManager()

class ButtonManager:
    def __init__(self):
        self.buttons = {
            "A": Button(5),
            "B": Button(6),
            "C": Button(16),
            "D": Button(24),
        }

    def depressed(self):
        return [label for label, button in self.buttons.items() if button.is_pressed]

class MockButtonManager:
    def depressed(self):
        return []