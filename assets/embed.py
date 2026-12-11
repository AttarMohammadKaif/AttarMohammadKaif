import base64, io
from PIL import Image

# Resize to 250x250 to keep hero.svg lightweight for GitHub
img = Image.open("avatar.png").resize((250, 250))
buf = io.BytesIO()
img.save(buf, format="PNG", optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

with open("hero.svg", "r", encoding="utf-8") as f:
    svg = f.read()

svg = svg.replace("PASTE_BASE64_HERE", b64)

with open("hero.svg", "w", encoding="utf-8") as f:
    f.write(svg)

print("Done! Open hero.svg in your browser to preview.")
