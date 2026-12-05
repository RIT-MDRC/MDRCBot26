import time
from adafruit_rgb_display.ili9341 import ILI9341

class ST7796S(ILI9341):
    def __init__(self, spi, dc, cs, rst=None, width=320, height=480, baudrate=24000000, rotation=0):
        super().__init__(
            spi,
            dc=dc,
            cs=cs,
            rst=rst,
            width=width,
            height=height,
            baudrate=baudrate,
            rotation=rotation,
        )

    def init(self):
        if self.rst is not None:
            self.rst.value = True
            time.sleep(0.01)
            self.rst.value = False
            time.sleep(0.01)
            self.rst.value = True
            time.sleep(0.12)

        # ST7796S Initialization Sequence
        for cmd, data in (
            (0x01, None),             # Software reset
            (0x11, None),             # Sleep out
            (0xF0, b"\xC3"),          # Command Set Control (enable extension 1)
            (0xF0, b"\x96"),          # Command Set Control (enable extension 2)
            (0x36, b"\x48"),          # Memory Data Access Control
            (0x3A, b"\x55"),          # Interface Pixel Format (16-bit RGB565)
            (0xB4, b"\x01"),          # Display Inversion Control
            (0xB6, b"\x80\x02\x3B"),  # Display Function Control
            (0xE8, b"\x40\x8A\x00\x00\x29\x19\xA5\x33"),  # Display Output Ctrl Adjust
            (0xC1, b"\x06"),          # Power Control 2
            (0xC2, b"\xA7"),          # Power Control 3
            (0xC5, b"\x18"),          # VCOM Control
            (0xE0, b"\xF0\x09\x0B\x06\x04\x15\x2F\x54\x42\x3C\x17\x14\x18\x1B"),  # Positive Gamma
            (0xE1, b"\xE0\x09\x0B\x06\x04\x03\x2B\x43\x42\x3B\x16\x14\x17\x1B"),  # Negative Gamma
            (0xF0, b"\x3C"),          # Command Set Control (disable extension 1)
            (0xF0, b"\x69"),          # Command Set Control (disable extension 2)
            (0x29, None),             # Display ON
        ):
            self.write(cmd, data)
            if cmd in (0x01, 0x11):
                time.sleep(0.12)