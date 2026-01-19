import os
import random
import io
from PIL import Image, ImageDraw, ImageFont, ImageFilter


def generate_noisy_text_captcha(
        text="How many cars are shown in the video?",
        width=None,
        height=None,
        font_size=None
):

    if width is None:
        width = random.randint(500, 700)
    if height is None:
        height = random.randint(150, 250)
    if font_size is None:
        font_size = random.randint(22, 36)
    bg_colors = [
        (245, 245, 250),
        (250, 248, 245),
        (245, 250, 245),
        (255, 250, 245),
        (248, 248, 255),
        (250, 245, 255),
        (255, 248, 248),
    ]
    bg_color = random.choice(bg_colors)
    text_colors = [
        (20, 20, 40),
        (40, 20, 20),
        (20, 40, 20),
        (30, 30, 30),
        (50, 25, 0),
        (0, 30, 50),
        (40, 0, 40),
    ]
    text_color = random.choice(text_colors)
    shadow_colors = [
        (180, 180, 180),
        (160, 170, 180),
        (190, 180, 170),
        (170, 180, 190),
        (175, 175, 185),
    ]
    shadow_color = random.choice(shadow_colors)
    shadow_offset_x = random.randint(1, 4)
    shadow_offset_y = random.randint(1, 4)

    image = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(image)


    font_options = [
        "arial.ttf",
        "Arial.ttf",
        "arialbd.ttf",
        "times.ttf",
        "timesbd.ttf",
        "calibri.ttf",
        "calibrib.ttf",
        "verdana.ttf",
        "verdanab.ttf",
        "georgia.ttf",
        "georgiab.ttf",
        "comic.ttf",
        "comicbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "C:\\Windows\\Fonts\\arial.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf",
        "C:\\Windows\\Fonts\\times.ttf",
        "C:\\Windows\\Fonts\\calibri.ttf",
        "C:\\Windows\\Fonts\\verdana.ttf",
        "C:\\Windows\\Fonts\\georgia.ttf",
    ]
    random.shuffle(font_options)

    font = None
    for font_path in font_options:
        try:
            font = ImageFont.truetype(font_path, font_size)
            break
        except:
            continue

    if font is None:
        font = ImageFont.load_default()

    words = text.split()
    lines = []
    current_line = []

    padding = random.randint(30, 60)

    for word in words:
        test_line = ' '.join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] < width - padding:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]

    if current_line:
        lines.append(' '.join(current_line))

    line_spacing = random.randint(5, 15)
    line_height = font_size + line_spacing
    total_height = len(lines) * line_height
    start_y = (height - total_height) // 2
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        y = start_y + (i * line_height)
        draw.text((x + shadow_offset_x, y + shadow_offset_y), line, font=font, fill=shadow_color)
        draw.text((x, y), line, font=font, fill=text_color)

    num_lines = random.randint(10, 18)
    for _ in range(num_lines):
        line_color = (
            random.randint(140, 210),
            random.randint(140, 210),
            random.randint(140, 210)
        )
        draw.line(
            (random.randint(0, width), random.randint(0, height),
             random.randint(0, width), random.randint(0, height)),
            fill=line_color,
            width=random.randint(1, 3)
        )
    num_points = random.randint(150, 300)
    for _ in range(num_points):
        draw.point(
            (random.randint(0, width), random.randint(0, height)),
            fill=(random.randint(140, 240), random.randint(140, 240), random.randint(140, 240))
        )
    num_curves = random.randint(4, 10)
    for _ in range(num_curves):
        start_x = random.randint(0, width)
        start_y = random.randint(0, height)
        points = [(start_x, start_y)]
        num_segments = random.randint(3, 6)
        for j in range(num_segments):
            points.append((
                points[-1][0] + random.randint(-60, 60),
                points[-1][1] + random.randint(-40, 40)
            ))
        curve_color = (
            random.randint(150, 210),
            random.randint(150, 210),
            random.randint(150, 210)
        )
        draw.line(points, fill=curve_color, width=random.randint(1, 2))

    transform_strength = random.uniform(0.05, 0.12)
    image = image.transform(
        (width, height),
        Image.AFFINE,
        (1, random.uniform(-transform_strength, transform_strength), 0,
         random.uniform(-transform_strength, transform_strength), 1, 0),
        resample=Image.BILINEAR,
    )
    blur_radius = random.uniform(0.3, 1.0)
    image = image.filter(ImageFilter.GaussianBlur(radius=blur_radius))
    if random.random() > 0.5:
        image = image.filter(ImageFilter.SHARPEN)

    if random.random() > 0.6:
        image = image.filter(ImageFilter.EDGE_ENHANCE)

    output = io.BytesIO()
    image.save(output, format="PNG")
    output.seek(0)

    return text, output.getvalue()