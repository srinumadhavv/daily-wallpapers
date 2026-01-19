from PIL import Image, ImageDraw, ImageFont
import math
import os

WIDTH, HEIGHT = 1290, 2796

def get_font(size):
    try:
        return ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", size)
    except:
        try:
            return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size)
        except:
            return ImageFont.load_default()


def draw_heart(draw, x, y, size, color):
    """Draw a heart shape centered at (x, y)"""
    r = size * 0.35
    offset_y = -size * 0.1
    draw.ellipse([x - r - r*0.5, y - r + offset_y, x - r*0.5 + r, y + r + offset_y], fill=color)
    draw.ellipse([x + r*0.5 - r, y - r + offset_y, x + r*0.5 + r, y + r + offset_y], fill=color)
    draw.polygon([
        (x - r - r*0.5, y + offset_y),
        (x + r + r*0.5, y + offset_y),
        (x, y + size * 0.55)
    ], fill=color)


# =============================================================================
# HEARTS THEME
# =============================================================================
def generate_hearts(day_of_year, total_days=365, filename="hearts.png"):
    """Hearts for past days, glowing heart for current, dots for future"""
    img = Image.new('RGB', (WIDTH, HEIGHT), (0, 0, 0))
    draw = ImageDraw.Draw(img)

    cols, rows = 15, 25
    margin_x, margin_top, margin_bottom = 75, 750, 700
    spacing_x = (WIDTH - 2 * margin_x) / (cols - 1)
    spacing_y = (HEIGHT - margin_top - margin_bottom) / (rows - 1)

    dot_positions = []
    for row in range(rows):
        for col in range(cols):
            x = margin_x + col * spacing_x
            y = margin_top + row * spacing_y
            dot_positions.append((x, y))
    dot_positions = dot_positions[:total_days]

    for i, (x, y) in enumerate(dot_positions):
        if i < day_of_year - 1:
            progress = i / max(1, day_of_year - 1)
            r = int(200 + 55 * progress)
            g = int(60 + 40 * progress)
            b = int(100 + 50 * progress)
            draw_heart(draw, x, y, 28, (r, g, b))
        elif i == day_of_year - 1:
            # Current day - glowing yellow heart
            for glow_size in range(45, 28, -3):
                alpha = int(60 * (1 - (glow_size - 28) / 17))
                draw_heart(draw, x, y, glow_size, (alpha, alpha // 2, 0))
            draw_heart(draw, x, y, 28, (255, 220, 0))
            draw_heart(draw, x, y, 16, (255, 255, 150))
        else:
            draw.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(45, 45, 45))

    days_remaining = total_days - day_of_year
    font = get_font(90)
    font_small = get_font(28)
    text = str(days_remaining)
    bbox = draw.textbbox((0, 0), text, font=font)
    draw.text(((WIDTH - bbox[2]) // 2, HEIGHT - 580), text, fill=(255, 120, 160), font=font)
    label_bbox = draw.textbbox((0, 0), "days remaining", font=font_small)
    draw.text(((WIDTH - label_bbox[2]) // 2, HEIGHT - 480), "days remaining", fill=(80, 40, 50), font=font_small)

    img.save(filename, 'PNG')


# =============================================================================
# PAC-MAN THEME HELPERS
# =============================================================================
def get_season(day):
    if day <= 90:
        return 'winter', (150, 200, 255)
    elif day <= 181:
        return 'spring', (255, 180, 200)
    elif day <= 273:
        return 'summer', (255, 220, 100)
    else:
        return 'autumn', (255, 140, 50)


def draw_snowflake(draw, x, y, size, color):
    for angle in range(0, 360, 60):
        rad = math.radians(angle)
        x2 = x + size * math.cos(rad)
        y2 = y + size * math.sin(rad)
        draw.line([(x, y), (x2, y2)], fill=color, width=2)
        branch_len = size * 0.4
        for branch_angle in [angle - 30, angle + 30]:
            brad = math.radians(branch_angle)
            bx = x + size * 0.6 * math.cos(rad)
            by = y + size * 0.6 * math.sin(rad)
            bx2 = bx + branch_len * math.cos(brad)
            by2 = by + branch_len * math.sin(brad)
            draw.line([(bx, by), (bx2, by2)], fill=color, width=1)


def draw_flower(draw, x, y, size, color):
    petal_size = size * 0.5
    for angle in range(0, 360, 72):
        rad = math.radians(angle)
        px = x + size * 0.4 * math.cos(rad)
        py = y + size * 0.4 * math.sin(rad)
        draw.ellipse([px - petal_size, py - petal_size, px + petal_size, py + petal_size], fill=color)
    draw.ellipse([x - size*0.25, y - size*0.25, x + size*0.25, y + size*0.25], fill=(255, 255, 200))


def draw_sun(draw, x, y, size, color):
    draw.ellipse([x - size*0.5, y - size*0.5, x + size*0.5, y + size*0.5], fill=color)
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        x1 = x + size * 0.6 * math.cos(rad)
        y1 = y + size * 0.6 * math.sin(rad)
        x2 = x + size * math.cos(rad)
        y2 = y + size * math.sin(rad)
        draw.line([(x1, y1), (x2, y2)], fill=color, width=2)


def draw_leaf(draw, x, y, size, color):
    draw.ellipse([x - size*0.6, y - size*0.4, x + size*0.4, y + size*0.5], fill=color)
    draw.line([(x - size*0.1, y + size*0.3), (x - size*0.1, y + size*0.7)], fill=(100, 60, 30), width=2)


def draw_cherry(draw, x, y, size):
    draw.ellipse([x - size*0.7, y - size*0.3, x - size*0.1, y + size*0.5], fill=(220, 20, 60))
    draw.ellipse([x + size*0.1, y - size*0.3, x + size*0.7, y + size*0.5], fill=(220, 20, 60))
    draw.line([(x - size*0.4, y - size*0.3), (x, y - size*0.7)], fill=(0, 100, 0), width=2)
    draw.line([(x + size*0.4, y - size*0.3), (x, y - size*0.7)], fill=(0, 100, 0), width=2)


def draw_strawberry(draw, x, y, size):
    points = [(x, y - size*0.5), (x + size*0.5, y + size*0.1), (x + size*0.3, y + size*0.5),
              (x - size*0.3, y + size*0.5), (x - size*0.5, y + size*0.1)]
    draw.polygon(points, fill=(255, 50, 50))
    for sx, sy in [(x-size*0.2, y), (x+size*0.2, y), (x, y+size*0.2)]:
        draw.ellipse([sx-2, sy-2, sx+2, sy+2], fill=(255, 255, 200))
    draw.ellipse([x - size*0.4, y - size*0.7, x + size*0.4, y - size*0.3], fill=(0, 150, 0))


def draw_orange(draw, x, y, size):
    draw.ellipse([x - size*0.5, y - size*0.5, x + size*0.5, y + size*0.5], fill=(255, 165, 0))
    draw.ellipse([x - size*0.1, y - size*0.7, x + size*0.3, y - size*0.4], fill=(0, 150, 0))


def draw_apple(draw, x, y, size):
    draw.ellipse([x - size*0.5, y - size*0.4, x + size*0.5, y + size*0.5], fill=(255, 0, 50))
    draw.rectangle([x - 2, y - size*0.6, x + 2, y - size*0.3], fill=(100, 60, 30))
    draw.ellipse([x, y - size*0.7, x + size*0.4, y - size*0.4], fill=(0, 150, 0))


def draw_melon(draw, x, y, size):
    draw.ellipse([x - size*0.6, y - size*0.5, x + size*0.6, y + size*0.5], fill=(50, 150, 50))
    draw.pieslice([x - size*0.5, y - size*0.4, x + size*0.5, y + size*0.4], 200, 340, fill=(255, 100, 100))


def draw_galaxian(draw, x, y, size):
    points = [(x, y - size*0.6), (x + size*0.5, y + size*0.4), (x + size*0.2, y + size*0.2),
              (x, y + size*0.5), (x - size*0.2, y + size*0.2), (x - size*0.5, y + size*0.4)]
    draw.polygon(points, fill=(0, 200, 255))
    draw.ellipse([x - size*0.15, y - size*0.2, x + size*0.15, y + size*0.1], fill=(255, 255, 0))


def draw_key(draw, x, y, size):
    draw.ellipse([x - size*0.4, y - size*0.5, x + size*0.4, y + size*0.1], fill=(255, 215, 0))
    draw.ellipse([x - size*0.2, y - size*0.3, x + size*0.2, y - size*0.05], fill=(0, 0, 0))
    draw.rectangle([x - size*0.1, y, x + size*0.1, y + size*0.6], fill=(255, 215, 0))
    draw.rectangle([x + size*0.1, y + size*0.3, x + size*0.3, y + size*0.45], fill=(255, 215, 0))


def draw_ghost(draw, x, y, size, color, eyes=True):
    draw.ellipse([x - size, y - size, x + size, y + size*0.3], fill=color)
    draw.rectangle([x - size, y - size*0.2, x + size, y + size*0.8], fill=color)
    wave_width = size * 0.4
    for i in range(5):
        wx = x - size + i * wave_width
        draw.ellipse([wx, y + size*0.5, wx + wave_width, y + size], fill=color)
    if eyes:
        eye_y = y - size*0.2
        draw.ellipse([x - size*0.55, eye_y - size*0.3, x - size*0.15, eye_y + size*0.2], fill=(255, 255, 255))
        draw.ellipse([x + size*0.15, eye_y - size*0.3, x + size*0.55, eye_y + size*0.2], fill=(255, 255, 255))
        draw.ellipse([x - size*0.45, eye_y - size*0.15, x - size*0.2, eye_y + size*0.15], fill=(0, 0, 200))
        draw.ellipse([x + size*0.2, eye_y - size*0.15, x + size*0.45, eye_y + size*0.15], fill=(0, 0, 200))


MILESTONE_FRUITS = {50: draw_cherry, 100: draw_strawberry, 150: draw_orange,
                    200: draw_apple, 250: draw_melon, 300: draw_galaxian, 350: draw_key}
GHOST_COLORS = {91: (255, 0, 0), 182: (255, 184, 255), 273: (0, 255, 255)}


# =============================================================================
# PAC-MAN THEME
# =============================================================================
def generate_pacman(day_of_year, total_days=365, filename="pacman.png"):
    """Enhanced Pac-Man with seasonal elements, fruits, ghosts"""
    img = Image.new('RGB', (WIDTH, HEIGHT), (0, 0, 0))
    draw = ImageDraw.Draw(img)

    cols, rows = 15, 25
    margin_x, margin_top, margin_bottom = 75, 750, 700
    spacing_x = (WIDTH - 2 * margin_x) / (cols - 1)
    spacing_y = (HEIGHT - margin_top - margin_bottom) / (rows - 1)

    dot_positions = []
    for row in range(rows):
        if row % 2 == 0:
            for col in range(cols):
                dot_positions.append((margin_x + col * spacing_x, margin_top + row * spacing_y))
        else:
            for col in range(cols - 1, -1, -1):
                dot_positions.append((margin_x + col * spacing_x, margin_top + row * spacing_y))
    dot_positions = dot_positions[:total_days]

    for i, (x, y) in enumerate(dot_positions):
        day_num = i + 1
        season, season_color = get_season(day_num)

        if i < day_of_year - 1:
            recency = i / max(1, day_of_year - 1)
            ghost_alpha = int(20 + 15 * recency)
            draw_ghost(draw, x, y, 10, (ghost_alpha, ghost_alpha, ghost_alpha + 10), eyes=False)
        elif i == day_of_year - 1:
            pass  # Pac-Man drawn later
        else:
            if day_num in MILESTONE_FRUITS:
                MILESTONE_FRUITS[day_num](draw, x, y, 22)
            elif day_num in GHOST_COLORS:
                draw_ghost(draw, x, y, 18, GHOST_COLORS[day_num])
            elif day_num % 50 == 0:
                for r in range(18, 12, -2):
                    draw.ellipse([x - r, y - r, x + r, y + r], fill=tuple(c // 4 for c in season_color))
                draw.ellipse([x - 12, y - 12, x + 12, y + 12], fill=season_color)
            else:
                if season == 'winter':
                    draw_snowflake(draw, x, y, 12, season_color)
                elif season == 'spring':
                    draw_flower(draw, x, y, 12, season_color)
                elif season == 'summer':
                    draw_sun(draw, x, y, 12, season_color)
                else:
                    draw_leaf(draw, x, y, 12, season_color)

    if day_of_year > 0 and day_of_year <= len(dot_positions):
        px, py = dot_positions[day_of_year - 1]
        if day_of_year < len(dot_positions):
            next_x, next_y = dot_positions[day_of_year]
            if next_x > px: angle_start, angle_end = 30, 330
            elif next_x < px: angle_start, angle_end = 210, 510
            elif next_y > py: angle_start, angle_end = 120, 420
            else: angle_start, angle_end = 300, 600
        else:
            angle_start, angle_end = 30, 330

        for r in range(45, 28, -3):
            alpha = int(50 * (1 - (r - 28) / 17))
            draw.ellipse([px - r, py - r, px + r, py + r], fill=(alpha, alpha // 2, 0))
        draw.pieslice([px - 28, py - 28, px + 28, py + 28], angle_start, angle_end, fill=(255, 220, 0))

        if angle_start == 30: eye_x, eye_y = px + 5, py - 12
        elif angle_start == 210: eye_x, eye_y = px - 5, py - 12
        elif angle_start == 120: eye_x, eye_y = px - 10, py + 5
        else: eye_x, eye_y = px - 10, py - 5
        draw.ellipse([eye_x - 4, eye_y - 4, eye_x + 4, eye_y + 4], fill=(0, 0, 0))

    days_remaining = total_days - day_of_year
    font = get_font(90)
    font_small = get_font(28)
    text = str(days_remaining)
    bbox = draw.textbbox((0, 0), text, font=font)
    draw.text(((WIDTH - bbox[2]) // 2, HEIGHT - 580), text, fill=(255, 220, 0), font=font)
    label_bbox = draw.textbbox((0, 0), "days remaining", font=font_small)
    draw.text(((WIDTH - label_bbox[2]) // 2, HEIGHT - 480), "days remaining", fill=(80, 70, 30), font=font_small)

    img.save(filename, 'PNG')


# =============================================================================
# BATCH GENERATION
# =============================================================================
def generate_all(theme, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    func = generate_hearts if theme == 'hearts' else generate_pacman

    print(f"\nGenerating {theme} wallpapers...")
    for day in range(1, 366):
        filename = os.path.join(output_dir, f"{day}.png")
        func(day, 365, filename)
        if day % 50 == 0:
            print(f"  {day}/365 complete")
    print(f"Done! {theme} wallpapers saved to {output_dir}")


if __name__ == "__main__":
    base_dir = "/Users/srinumadhavvysyaraju/Documents/wallpapers"

    generate_all('hearts', os.path.join(base_dir, 'hearts'))
    generate_all('pacman', os.path.join(base_dir, 'pacman'))

    print("\n" + "="*50)
    print("All wallpapers generated!")
    print("  - Hearts: wallpapers/hearts/")
    print("  - Pac-Man: wallpapers/pacman/")
    print("="*50)
