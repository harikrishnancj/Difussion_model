from PIL import Image, ImageDraw, ImageFont

# =========================
# 1. SETUP CANVAS
# =========================
try:
    img = Image.open("out.png").convert("RGBA")
except FileNotFoundError:
    # Creating a 1000x1000 placeholder if out.png is missing
    img = Image.new("RGBA", (1000, 1000), (200, 200, 200, 255))

draw = ImageDraw.Draw(img)
W, H = img.size

# =========================
# 2. CONFIGURATION
# =========================
LEFT_MARGIN = int(W * 0.08)
BLOCK_COLOR = (28, 88, 154)   # Blue box color
INK_WHITE = (255, 255, 255)
INK_PRIMARY = (10, 25, 80)    # Navy Blue
INK_SECONDARY = (60, 60, 60)  # Gray

# =========================
# 3. DRAW WHITE HALF-BACKGROUND
# =========================
# This creates the "white box" effect on the left 50% of the image
draw.rectangle([0, 0, W // 2, H], fill=(255, 255, 255, 255))

# =========================
# 4. FONTS
# =========================
try:
    font_company = ImageFont.truetype("arialbd.ttf", int(H * 0.055))
    font_hiring_big = ImageFont.truetype("arialbd.ttf", int(H * 0.08))
    font_hiring_small = ImageFont.truetype("arial.ttf", int(H * 0.045))
    font_details = ImageFont.truetype("arial.ttf", int(H * 0.042))
    font_bottom = ImageFont.truetype("arial.ttf", int(H * 0.04))
except:
    font_company = font_hiring_big = font_hiring_small = font_details = font_bottom = ImageFont.load_default()

# =========================
# 5. DRAWING TEXT (LEFT HALF ONLY)
# =========================
y = int(H * 0.10)

# Company Name
draw.text((LEFT_MARGIN, y), "SAASVAAP", fill=INK_PRIMARY, font=font_company)
y += int(H * 0.12)

# Header
draw.text((LEFT_MARGIN, y), "WE ARE", fill=INK_SECONDARY, font=font_hiring_small)
y += int(H * 0.06)

# HIRING NOW (Blue Box + White Text)
text_hiring = " HIRING NOW "
bbox = draw.textbbox((LEFT_MARGIN, y), text_hiring, font=font_hiring_big)
draw.rectangle([bbox[0], bbox[1] - 5, bbox[2], bbox[3] + 5], fill=BLOCK_COLOR)
draw.text((LEFT_MARGIN, y), text_hiring, fill=INK_WHITE, font=font_hiring_big)
y += int(H * 0.18)

# Details
details = [
    "Position : HR",
    "Qualification : MBA",
    "Experience : 0 - 1 Year"
]
for line in details:
    draw.text((LEFT_MARGIN, y), line, fill=INK_SECONDARY, font=font_details)
    y += int(H * 0.07)

# Footer
y = int(H * 0.82)
draw.text((LEFT_MARGIN, y), "Send your CV to:", fill=INK_SECONDARY, font=font_bottom)
y += int(H * 0.06)
draw.text((LEFT_MARGIN, y), "a@email.com", fill=BLOCK_COLOR, font=font_bottom)

# =========================
# 6. SAVE OUTPUT
# =========================
img.save("white_half_split_poster.png")
print("✅ Poster created with white background on the left half.")