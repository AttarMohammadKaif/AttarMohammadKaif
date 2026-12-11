import base64
import io
from PIL import Image

# 1. Resize avatar.png to 250x250 and encode to Base64
img = Image.open("avatar.png").resize((250, 250))
buf = io.BytesIO()
img.save(buf, format="PNG", optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

# 2. Build the <image> tag dynamically
image_tag = (
    f'  <image href="data:image/png;base64,{b64}" '
    f'x="70" y="45" width="250" height="250" '
    f'clip-path="url(#avatar-clip)" preserveAspectRatio="xMidYMid slice" />\n'
)

# 3. Read hero.svg and insert the tag right before the blue border <rect>
with open("hero.svg", "r", encoding="utf-8") as f:
    svg = f.read()

target = '  <rect x="70" y="45" width="250" height="250" rx="22" fill="none"'

if target in svg:
    svg = svg.replace(target, image_tag + target, 1)
    with open("hero.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("Success! Full-square photo embedded into hero.svg.")
else:
    print("Could not find the target <rect> line in hero.svg.")
