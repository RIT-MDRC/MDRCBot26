import board
import digitalio
from PIL import Image, ImageDraw

from adafruit_rgb_display import ili9341

cs_pin = digitalio.DigitalInOut(board.CE0)
dc_pin = digitalio.DigitalInOut(board.D25)
reset_pin = digitalio.DigitalInOut(board.D24)

# Turn on the Backlight
backlight = digitalio.DigitalInOut(board.D27)
backlight.switch_to_output()
backlight.value = True

BAUDRATE = 24000000

spi = board.SPI()

disp = ili9341.ILI9341(
    spi,
    rotation=180,
    cs=cs_pin,
    dc=dc_pin,
    rst=reset_pin,
    baudrate=BAUDRATE,
)

if disp.rotation % 180 == 90:
    height = disp.width
    width= disp.height
else:
    width = disp.width
    height = disp.height
image = Image.new("RGB", (width, height))

# Get drawing object to draw on image.
draw = ImageDraw.Draw(image)

# Draw a black filled box to clear the image.
draw.rectangle((0, 0, width, height), outline=0, fill=(0, 0, 0))
disp.image(image)

image = Image.open("ritmdrc.jpg").convert("RGB")

# Fit the full image inside (width, height) without cropping
image.thumbnail((width, height), Image.BICUBIC)

# Center the fitted image on a black background canvas
canvas = Image.new("RGB", (width, height), (0, 0, 0))
paste_x = (width - image.width) // 2
paste_y = (height - image.height) // 2
canvas.paste(image, (paste_x, paste_y))

disp.image(canvas)

# Display image.
r, g, b = image.split()
image = Image.merge("RGB", (b, g, r))
disp.image(image)
PINOUTS = {
    ""
}

print("Done")