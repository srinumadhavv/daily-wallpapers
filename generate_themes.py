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
    # Heart using two circles and a triangle
    r = size * 0.35
    offset_y = -size * 0.1

    # Left circle
    draw.ellipse([x - r - r*0.5, y - r + offset_y, x - r*0.5 + r, y + r + offset_y], fill=color)
    # Right circle
    draw.ellipse([x + r*0.5 - r, y - r + offset_y, x + r*0.5 + r, y + r + offset_y], fill=color)
    # Bottom triangle
    draw.polygon([
        (x - r - r*0.5, y + offset_y),
        (x + r + r*0.5, y + offset_y),
        (x, y + size * 0.55)
    ], fill=color)


# =============================================================================
# HEARTS THEME - Same layout as day theme, hearts for past days
# =============================================================================
def concept_hearts(day_of_year, total_days=365, filename="hearts.png"):
    """Same grid as day theme: hearts for past, glowing heart for current, dots for future"""
    img = Image.new('RGB', (WIDTH, HEIGHT), (0, 0, 0))  # AMOLED black
    draw = ImageDraw.Draw(img)

    # Grid layout matching day theme
    cols = 15
    rows = 25  # 15 * 25 = 375 > 365

    margin_x = 80
    margin_top = 450
    margin_bottom = 650

    spacing_x = (WIDTH - 2 * margin_x) / (cols - 1)
    spacing_y = (HEIGHT - margin_top - margin_bottom) / (rows - 1)

    # Generate positions (left to right, top to bottom)
    dot_positions = []
    for row in range(rows):
        for col in range(cols):
            x = margin_x + col * spacing_x
            y = margin_top + row * spacing_y
            dot_positions.append((x, y))

    dot_positions = dot_positions[:total_days]

    # Draw elements
    for i, (x, y) in enumerate(dot_positions):
        if i < day_of_year - 1:
            # Past days - hearts (pink/red gradient)
            progress = i / max(1, day_of_year - 1)
            r = int(200 + 55 * progress)
            g = int(60 + 40 * progress)
            b = int(100 + 50 * progress)
            color = (r, g, b)
            draw_heart(draw, x, y, 28, color)
        elif i == day_of_year - 1:
            # Current day - glowing heart
            # Outer glow
            for glow_size in range(45, 28, -3):
                alpha = int(60 * (1 - (glow_size - 28) / 17))
                glow_color = (alpha, alpha // 3, alpha // 2)
                draw_heart(draw, x, y, glow_size, glow_color)
            # Bright heart
            draw_heart(draw, x, y, 28, (255, 100, 150))
            # White center highlight
            draw_heart(draw, x, y, 16, (255, 200, 220))
        else:
            # Future days - dim gray dots (same as day theme)
            dot_size = 10
            gray = 45
            draw.ellipse([x - dot_size, y - dot_size, x + dot_size, y + dot_size],
                        fill=(gray, gray, gray))

    # Days remaining text
    days_remaining = total_days - day_of_year
    font = get_font(90)
    font_small = get_font(28)

    text = str(days_remaining)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_x = (WIDTH - bbox[2]) // 2
    draw.text((text_x, HEIGHT - 480), text, fill=(255, 120, 160), font=font)

    label = "days remaining"
    label_bbox = draw.textbbox((0, 0), label, font=font_small)
    label_x = (WIDTH - label_bbox[2]) // 2
    draw.text((label_x, HEIGHT - 380), label, fill=(80, 40, 50), font=font_small)

    img.save(filename, 'PNG')
    print(f"Created: {filename}")


# =============================================================================
# PAC-MAN THEME - Top to bottom, days remaining at bottom
# =============================================================================
def concept_pacman(day_of_year, total_days=365, filename="pacman.png"):
    """Pac-Man moving top to bottom, eating dots as days pass"""
    img = Image.new('RGB', (WIDTH, HEIGHT), (0, 0, 0))  # AMOLED black
    draw = ImageDraw.Draw(img)

    # Grid layout - top to bottom snake pattern
    cols = 15
    rows = 25

    margin_x = 80
    margin_top = 450
    margin_bottom = 650

    spacing_x = (WIDTH - 2 * margin_x) / (cols - 1)
    spacing_y = (HEIGHT - margin_top - margin_bottom) / (rows - 1)

    # Generate positions in snake pattern (top to bottom)
    dot_positions = []
    for row in range(rows):
        if row % 2 == 0:  # Left to right
            for col in range(cols):
                x = margin_x + col * spacing_x
                y = margin_top + row * spacing_y
                dot_positions.append((x, y))
        else:  # Right to left
            for col in range(cols - 1, -1, -1):
                x = margin_x + col * spacing_x
                y = margin_top + row * spacing_y
                dot_positions.append((x, y))

    dot_positions = dot_positions[:total_days]

    # Draw dots
    for i, (x, y) in enumerate(dot_positions):
        if i < day_of_year - 1:
            # Eaten dots - very faint
            draw.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(15, 15, 20))
        elif i == day_of_year - 1:
            # Pac-Man position - will draw after
            pass
        else:
            # Remaining dots - bright yellow (shows days left!)
            # Power pellets every 50 days
            if i % 50 == 0:
                draw.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(255, 220, 150))
            else:
                draw.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(255, 200, 100))

    # Draw Pac-Man at current position
    if day_of_year > 0 and day_of_year <= len(dot_positions):
        px, py = dot_positions[day_of_year - 1]

        # Determine mouth direction based on next dot
        if day_of_year < len(dot_positions):
            next_x, next_y = dot_positions[day_of_year]
            if next_x > px:
                angle_start, angle_end = 30, 330  # Right
            elif next_x < px:
                angle_start, angle_end = 210, 510  # Left
            elif next_y > py:
                angle_start, angle_end = 120, 420  # Down
            else:
                angle_start, angle_end = 300, 600  # Up
        else:
            angle_start, angle_end = 120, 420  # Default down (end of year)

        # Glow effect
        for r in range(50, 30, -4):
            alpha = int(40 * (1 - (r - 30) / 20))
            draw.ellipse([px - r, py - r, px + r, py + r], fill=(alpha, alpha // 2, 0))

        # Pac-Man body
        pacman_size = 32
        draw.pieslice(
            [px - pacman_size, py - pacman_size, px + pacman_size, py + pacman_size],
            angle_start, angle_end,
            fill=(255, 220, 0)
        )

        # Eye position based on direction
        if angle_start == 30:  # Right
            eye_x, eye_y = px + 5, py - 15
        elif angle_start == 210:  # Left
            eye_x, eye_y = px - 5, py - 15
        elif angle_start == 120:  # Down
            eye_x, eye_y = px - 12, py + 5
        else:  # Up
            eye_x, eye_y = px - 12, py - 5
        draw.ellipse([eye_x - 5, eye_y - 5, eye_x + 5, eye_y + 5], fill=(0, 0, 0))

    # Days remaining text at bottom
    days_remaining = total_days - day_of_year
    font = get_font(90)
    font_small = get_font(28)

    text = str(days_remaining)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_x = (WIDTH - bbox[2]) // 2
    draw.text((text_x, HEIGHT - 480), text, fill=(255, 220, 0), font=font)

    label = "days remaining"
    label_bbox = draw.textbbox((0, 0), label, font=font_small)
    label_x = (WIDTH - label_bbox[2]) // 2
    draw.text((label_x, HEIGHT - 380), label, fill=(60, 55, 30), font=font_small)

    img.save(filename, 'PNG')
    print(f"Created: {filename}")


# =============================================================================
# Batch generation
# =============================================================================
def generate_all_wallpapers(theme, output_dir):
    """Generate all 365 wallpapers for a theme"""
    os.makedirs(output_dir, exist_ok=True)

    theme_func = {
        'pacman': concept_pacman,
        'hearts': concept_hearts
    }.get(theme)

    if not theme_func:
        print(f"Unknown theme: {theme}")
        return

    print(f"Generating {theme} wallpapers...")
    for day in range(1, 366):
        filename = os.path.join(output_dir, f"{day}.png")
        theme_func(day, 365, filename)
        if day % 50 == 0:
            print(f"  Progress: {day}/365")

    print(f"Done! Generated 365 wallpapers in {output_dir}")


if __name__ == "__main__":
    import sys

    base_dir = "/Users/srinumadhavvysyaraju/Documents/wallpapers"

    if len(sys.argv) > 1:
        theme = sys.argv[1].lower()
        if theme == 'all':
            generate_all_wallpapers('pacman', os.path.join(base_dir, 'pacman'))
            generate_all_wallpapers('hearts', os.path.join(base_dir, 'hearts'))
        elif theme in ['pacman', 'hearts']:
            generate_all_wallpapers(theme, os.path.join(base_dir, theme))
        else:
            print(f"Usage: python3 generate_themes.py [pacman|hearts|all]")
    else:
        # Generate samples
        print("Generating sample wallpapers (day 150)...")
        concept_pacman(150, 365, os.path.join(base_dir, "sample_pacman.png"))
        concept_hearts(150, 365, os.path.join(base_dir, "sample_hearts.png"))
        print("\nTo generate all 365 wallpapers:")
        print("  python3 generate_themes.py pacman")
        print("  python3 generate_themes.py hearts")
        print("  python3 generate_themes.py all")
