from PIL import Image, ImageDraw, ImageFont

# --- Poster Configuration ---
# Create a new image with a solid pink background
width, height = 1200, 1200
background_color = "#FFC0CB"  # Light pink
poster = Image.new("RGB", (width, height), background_color)
draw = ImageDraw.Draw(poster)

# Define colors for the text and ghost
text_color = "#800080"  # Purple
ghost_color = "#FFFFFF" # White
outline_color = "#D3D3D3" # Light gray for ghost outline

# --- Fonts ---
# You can use a system font or download a .ttf file and specify its path.
# For simplicity, we'll use a default font here.
try:
    slogan_font = ImageFont.truetype("arialbd.ttf", 60)
    title_font = ImageFont.truetype("arialbd.ttf", 100)
    values_font = ImageFont.truetype("arial.ttf", 45)
    
except IOError:
    print("Default font 'arialbd.ttf' not found. Using a basic font.")
    slogan_font = ImageFont.load_default()
    title_font = ImageFont.load_default()
    values_font = ImageFont.load_default()
    
# --- Slogans ---
title = "Team Spirit Poster"
slogans = [
    "Haunting the Competition!",
    "Ghosting Limits, Creating Legends!",
    "Where Every Idea Shines Bright!"
]

# --- Team Values ---
values = [
    "Collaboration: We work as one.",
    "Innovation: We dare to be different.",
    "Resilience: We never give up.",
    "Respect: We value every voice."
]

# --- Drawing the Creative Ghost Mascot ---
def draw_creative_ghost(draw_context, x, y, size):
    """Draws a more creative and expressive ghost mascot."""
    
    # Body shape with a slightly more defined head and flowing bottom
    # Base ellipse for the head
    head_height_ratio = 0.6
    body_width_ratio = 0.9
    
    head_width = size * body_width_ratio
    head_height = size * head_height_ratio
    
    head_x = x + (size - head_width) / 2
    head_y = y
    
    # Draw the main head shape
    draw_context.ellipse([head_x, head_y, head_x + head_width, head_y + head_height], fill=ghost_color, outline=outline_color, width=3)

    # Draw the wavy bottom part
    bottom_start_y = head_y + head_height * 0.8
    bottom_peak_height = size * 0.1
    
    # Points for a wavy bottom
    wavy_points = [
        (head_x, bottom_start_y),
        (head_x + head_width * 0.15, bottom_start_y + bottom_peak_height),
        (head_x + head_width * 0.35, bottom_start_y),
        (head_x + head_width * 0.5, bottom_start_y + bottom_peak_height),
        (head_x + head_width * 0.65, bottom_start_y),
        (head_x + head_width * 0.85, bottom_start_y + bottom_peak_height),
        (head_x + head_width, bottom_start_y),
        (head_x + head_width, head_y + head_height),
        (head_x, head_y + head_height)
    ]
    draw_context.polygon(wavy_points, fill=ghost_color, outline=outline_color, width=3)

    # Eyes (more expressive)
    eye_radius = int(size * 0.08)
    eye_y = head_y + head_height * 0.35
    
    left_eye_center_x = head_x + head_width * 0.35
    right_eye_center_x = head_x + head_width * 0.65
    
    # Left eye
    draw_context.ellipse([left_eye_center_x - eye_radius, eye_y - eye_radius,
                          left_eye_center_x + eye_radius, eye_y + eye_radius], fill="black")
    # Right eye
    draw_context.ellipse([right_eye_center_x - eye_radius, eye_y - eye_radius,
                          right_eye_center_x + eye_radius, eye_y + eye_radius], fill="black")

    # Mouth (a simple, friendly curve)
    mouth_y = head_y + head_height * 0.6
    mouth_width = head_width * 0.4
    mouth_height = size * 0.05
    
    draw_context.arc([head_x + (head_width - mouth_width) / 2, mouth_y,
                      head_x + (head_width + mouth_width) / 2, mouth_y + mouth_height],
                     start=0, end=180, fill="black", width=5)

# --- Laying out the Poster Content ---
margin = 50

# Draw the main title
title_bbox = draw.textbbox((0, 0), title, font=title_font)
title_width = title_bbox[2] - title_bbox[0]
title_x = (width - title_width) / 2
title_y = margin
draw.text((title_x, title_y), title, font=title_font, fill=text_color)

# Draw the creative ghost mascot below the title
ghost_size = 300 # Slightly larger for more detail
ghost_x = (width - ghost_size) / 2
ghost_y = title_y + (title_bbox[3] - title_bbox[1]) + margin
draw_creative_ghost(draw, ghost_x, ghost_y, ghost_size) # Call the new function

# Draw the slogans (fully aligned and below the ghost)
current_y = ghost_y + ghost_size + margin
for slogan in slogans:
    slogan_bbox = draw.textbbox((0, 0), slogan, font=slogan_font)
    slogan_width = slogan_bbox[2] - slogan_bbox[0]
    draw.text(((width - slogan_width) / 2, current_y), slogan, font=slogan_font, fill=text_color)
    current_y += slogan_bbox[3] - slogan_bbox[1] + 20  # Add some spacing

# Draw the values section
current_y += margin
draw.text((margin, current_y), "Our Values:", font=slogan_font, fill=text_color)
current_y += (slogan_bbox[3] - slogan_bbox[1]) + 20

for value in values:
    draw.text((margin, current_y), value, font=values_font, fill=text_color)
    current_y += (values_font.getbbox(value)[3] - values_font.getbbox(value)[1]) + 20  # Spacing for values

# --- Save the Poster ---
output_path = "team_spirit_poster_creative_ghost.png"
poster.save(output_path)
print(f"Poster created and saved as '{output_path}'")