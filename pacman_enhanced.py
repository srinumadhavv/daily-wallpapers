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


def get_season(day):
    """Returns season name and color based on day of year"""
    if day <= 90:  # Winter (Jan-Mar)
        return 'winter', (150, 200, 255)  # Ice blue
    elif day <= 181:  # Spring (Apr-Jun)
        return 'spring', (255, 180, 200)  # Cherry blossom pink
    elif day <= 273:  # Summer (Jul-Sep)
        return 'summer', (255, 220, 100)  # Sunny yellow
    else:  # Autumn (Oct-Dec)
        return 'autumn', (255, 140, 50)  # Orange leaf


def draw_snowflake(draw, x, y, size, color):
    """Draw a simple snowflake"""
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
    """Draw a cherry blossom flower"""
    petal_size = size * 0.5
    for angle in range(0, 360, 72):
        rad = math.radians(angle)
        px = x + size * 0.4 * math.cos(rad)
        py = y + size * 0.4 * math.sin(rad)
        draw.ellipse([px - petal_size, py - petal_size,
                      px + petal_size, py + petal_size], fill=color)
    draw.ellipse([x - size*0.25, y - size*0.25, x + size*0.25, y + size*0.25],
                 fill=(255, 255, 200))


def draw_sun(draw, x, y, size, color):
    """Draw a simple sun"""
    draw.ellipse([x - size*0.5, y - size*0.5, x + size*0.5, y + size*0.5], fill=color)
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        x1 = x + size * 0.6 * math.cos(rad)
        y1 = y + size * 0.6 * math.sin(rad)
        x2 = x + size * math.cos(rad)
        y2 = y + size * math.sin(rad)
        draw.line([(x1, y1), (x2, y2)], fill=color, width=2)


def draw_leaf(draw, x, y, size, color):
    """Draw an autumn leaf"""
    draw.ellipse([x - size*0.6, y - size*0.4, x + size*0.4, y + size*0.5], fill=color)
    draw.line([(x - size*0.1, y + size*0.3), (x - size*0.1, y + size*0.7)],
              fill=(100, 60, 30), width=2)


def draw_cherry(draw, x, y, size):
    """Draw cherry fruit (day 50)"""
    draw.ellipse([x - size*0.7, y - size*0.3, x - size*0.1, y + size*0.5], fill=(220, 20, 60))
    draw.ellipse([x + size*0.1, y - size*0.3, x + size*0.7, y + size*0.5], fill=(220, 20, 60))
    draw.line([(x - size*0.4, y - size*0.3), (x, y - size*0.7)], fill=(0, 100, 0), width=2)
    draw.line([(x + size*0.4, y - size*0.3), (x, y - size*0.7)], fill=(0, 100, 0), width=2)


def draw_strawberry(draw, x, y, size):
    """Draw strawberry fruit (day 100)"""
    points = [
        (x, y - size*0.5),
        (x + size*0.5, y + size*0.1),
        (x + size*0.3, y + size*0.5),
        (x - size*0.3, y + size*0.5),
        (x - size*0.5, y + size*0.1),
    ]
    draw.polygon(points, fill=(255, 50, 50))
    for sx, sy in [(x-size*0.2, y), (x+size*0.2, y), (x, y+size*0.2)]:
        draw.ellipse([sx-2, sy-2, sx+2, sy+2], fill=(255, 255, 200))
    draw.ellipse([x - size*0.4, y - size*0.7, x + size*0.4, y - size*0.3], fill=(0, 150, 0))


def draw_orange(draw, x, y, size):
    """Draw orange fruit (day 150)"""
    draw.ellipse([x - size*0.5, y - size*0.5, x + size*0.5, y + size*0.5], fill=(255, 165, 0))
    draw.ellipse([x - size*0.1, y - size*0.7, x + size*0.3, y - size*0.4], fill=(0, 150, 0))


def draw_apple(draw, x, y, size):
    """Draw apple fruit (day 200)"""
    draw.ellipse([x - size*0.5, y - size*0.4, x + size*0.5, y + size*0.5], fill=(255, 0, 50))
    draw.rectangle([x - 2, y - size*0.6, x + 2, y - size*0.3], fill=(100, 60, 30))
    draw.ellipse([x, y - size*0.7, x + size*0.4, y - size*0.4], fill=(0, 150, 0))


def draw_melon(draw, x, y, size):
    """Draw melon/watermelon (day 250)"""
    draw.ellipse([x - size*0.6, y - size*0.5, x + size*0.6, y + size*0.5], fill=(50, 150, 50))
    draw.pieslice([x - size*0.5, y - size*0.4, x + size*0.5, y + size*0.4],
                  200, 340, fill=(255, 100, 100))


def draw_galaxian(draw, x, y, size):
    """Draw galaxian ship (day 300)"""
    points = [
        (x, y - size*0.6),
        (x + size*0.5, y + size*0.4),
        (x + size*0.2, y + size*0.2),
        (x, y + size*0.5),
        (x - size*0.2, y + size*0.2),
        (x - size*0.5, y + size*0.4),
    ]
    draw.polygon(points, fill=(0, 200, 255))
    draw.ellipse([x - size*0.15, y - size*0.2, x + size*0.15, y + size*0.1], fill=(255, 255, 0))


def draw_key(draw, x, y, size):
    """Draw key (day 350)"""
    draw.ellipse([x - size*0.4, y - size*0.5, x + size*0.4, y + size*0.1], fill=(255, 215, 0))
    draw.ellipse([x - size*0.2, y - size*0.3, x + size*0.2, y - size*0.05], fill=(0, 0, 0))
    draw.rectangle([x - size*0.1, y, x + size*0.1, y + size*0.6], fill=(255, 215, 0))
    draw.rectangle([x + size*0.1, y + size*0.3, x + size*0.3, y + size*0.45], fill=(255, 215, 0))


def draw_ghost(draw, x, y, size, color, eyes=True):
    """Draw a Pac-Man ghost"""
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


MILESTONE_FRUITS = {
    50: draw_cherry,
    100: draw_strawberry,
    150: draw_orange,
    200: draw_apple,
    250: draw_melon,
    300: draw_galaxian,
    350: draw_key,
}

# Ghost colors for quarters
GHOST_COLORS = {
    91: (255, 0, 0),      # Blinky - Red (Q1)
    182: (255, 184, 255), # Pinky - Pink (Q2)
    273: (0, 255, 255),   # Inky - Cyan (Q3)
}


def concept_pacman_enhanced(day_of_year, total_days=365, filename="pacman.png"):
    """Enhanced Pac-Man matching day theme layout exactly"""
    img = Image.new('RGB', (WIDTH, HEIGHT), (0, 0, 0))  # AMOLED black
    draw = ImageDraw.Draw(img)

    # EXACT layout matching day theme
    cols = 15
    rows = 25

    # Match day theme margins exactly
    margin_x = 75
    margin_top = 550      # More top space for lock screen time
    margin_bottom = 900   # More bottom space for widgets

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

    # Draw dots/elements
    for i, (x, y) in enumerate(dot_positions):
        day_num = i + 1
        season, season_color = get_season(day_num)

        if i < day_of_year - 1:
            # EATEN: Faint ghost silhouette trail
            # Fade based on how recently eaten (more recent = slightly brighter)
            recency = i / max(1, day_of_year - 1)  # 0 = oldest, 1 = most recent
            ghost_alpha = int(20 + 15 * recency)  # Range 20-35
            ghost_color = (ghost_alpha, ghost_alpha, ghost_alpha + 10)
            draw_ghost(draw, x, y, 10, ghost_color, eyes=False)

        elif i == day_of_year - 1:
            # Pac-Man position - draw later
            pass

        else:
            # REMAINING: Check for milestone fruits
            if day_num in MILESTONE_FRUITS:
                MILESTONE_FRUITS[day_num](draw, x, y, 22)
            # Ghost at quarter boundaries
            elif day_num in GHOST_COLORS:
                draw_ghost(draw, x, y, 18, GHOST_COLORS[day_num])
            # Power pellets every 50 days (except milestones)
            elif day_num % 50 == 0:
                for r in range(18, 12, -2):
                    glow = tuple(c // 4 for c in season_color)
                    draw.ellipse([x - r, y - r, x + r, y + r], fill=glow)
                draw.ellipse([x - 12, y - 12, x + 12, y + 12], fill=season_color)
            else:
                # Seasonal elements
                element_size = 12
                if season == 'winter':
                    draw_snowflake(draw, x, y, element_size, season_color)
                elif season == 'spring':
                    draw_flower(draw, x, y, element_size, season_color)
                elif season == 'summer':
                    draw_sun(draw, x, y, element_size, season_color)
                else:  # autumn
                    draw_leaf(draw, x, y, element_size, season_color)

    # Draw Pac-Man at current position
    if day_of_year > 0 and day_of_year <= len(dot_positions):
        px, py = dot_positions[day_of_year - 1]

        # Determine direction
        if day_of_year < len(dot_positions):
            next_x, next_y = dot_positions[day_of_year]
            if next_x > px:
                angle_start, angle_end = 30, 330
            elif next_x < px:
                angle_start, angle_end = 210, 510
            elif next_y > py:
                angle_start, angle_end = 120, 420
            else:
                angle_start, angle_end = 300, 600
        else:
            angle_start, angle_end = 30, 330

        # Glow
        for r in range(45, 28, -3):
            alpha = int(50 * (1 - (r - 28) / 17))
            draw.ellipse([px - r, py - r, px + r, py + r], fill=(alpha, alpha // 2, 0))

        # Pac-Man
        pacman_size = 28
        draw.pieslice(
            [px - pacman_size, py - pacman_size, px + pacman_size, py + pacman_size],
            angle_start, angle_end,
            fill=(255, 220, 0)
        )

        # Eye
        if angle_start == 30:
            eye_x, eye_y = px + 5, py - 12
        elif angle_start == 210:
            eye_x, eye_y = px - 5, py - 12
        elif angle_start == 120:
            eye_x, eye_y = px - 10, py + 5
        else:
            eye_x, eye_y = px - 10, py - 5
        draw.ellipse([eye_x - 4, eye_y - 4, eye_x + 4, eye_y + 4], fill=(0, 0, 0))

    # Days remaining text - EXACT position as day theme
    days_remaining = total_days - day_of_year
    font = get_font(90)
    font_small = get_font(28)

    text = str(days_remaining)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_x = (WIDTH - bbox[2]) // 2
    text_y = HEIGHT - 550  # Match day theme position
    draw.text((text_x, text_y), text, fill=(255, 220, 0), font=font)

    label = "days remaining"
    label_bbox = draw.textbbox((0, 0), label, font=font_small)
    label_x = (WIDTH - label_bbox[2]) // 2
    draw.text((label_x, text_y + 100), label, fill=(80, 70, 30), font=font_small)

    img.save(filename, 'PNG')
    print(f"Created: {filename}")


if __name__ == "__main__":
    base_dir = "/Users/srinumadhavvysyaraju/Documents/wallpapers"
    print("Generating enhanced Pac-Man sample (day 150)...")
    concept_pacman_enhanced(150, 365, os.path.join(base_dir, "sample_pacman_enhanced.png"))
    print("Done!")
