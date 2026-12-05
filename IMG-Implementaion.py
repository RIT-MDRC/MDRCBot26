import board
import digitalio
from PIL import Image, ImageDraw
from st7796s import ST7796S

cs_pin = digitalio.DigitalInOut(board.CE0)
dc_pin = digitalio.DigitalInOut(board.D25)
reset_pin = digitalio.DigitalInOut(board.D24)

# Turn on the Backlight
backlight = digitalio.DigitalInOut(board.D27)
backlight.switch_to_output()
backlight.value = True



BAUDRATE = 24000000

spi = board.SPI()

disp = ST7796S(
    spi,
    rotation=180,
    cs=cs_pin,
    dc=dc_pin,
    rst=reset_pin,
    width=320,
    height=480,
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
image.thumbnail((width, height), Image.BICUBIC)

canvas = Image.new("RGB", (width, height), (0, 0, 0))
paste_x = (width - image.width) // 2
paste_y = (height - image.height) // 2
canvas.paste(image, (paste_x, paste_y))

# Keep the R/B swap if reds and blues are inverted; remove these 2 lines if colors look swapped
r, g, b = canvas.split()
canvas = Image.merge("RGB", (b, g, r))

disp.image(canvas)
print("Done")

