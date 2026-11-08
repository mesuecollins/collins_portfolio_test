import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

def create_preview_image(background_path, output_path, title, author, twitter, linkedin, fa_icons=None, accent_color=(66, 133, 244, 255), tint_color=None):
    # Load background
    bg = Image.open(background_path).convert('RGBA')
    bg = bg.resize((1200, 630), Image.Resampling.LANCZOS)

    # Apply optional subtle color tint to differentiate backgrounds
    if tint_color:
        tint_layer = Image.new('RGBA', bg.size, tint_color)
        bg = Image.blend(bg, tint_layer, 0.25)

    # Darken and blur background for high contrast
    bg = bg.filter(ImageFilter.GaussianBlur(8))
    overlay = Image.new('RGBA', bg.size, (8, 12, 22, 195))
    img = Image.alpha_composite(bg, overlay)

    draw = ImageDraw.Draw(img)

    # Load bolder fonts
    try:
        title_font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 66)
        meta_font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 38)
        social_font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 28)
    except IOError:
        title_font = ImageFont.load_default()
        meta_font = ImageFont.load_default()
        social_font = ImageFont.load_default()

    try:
        fa_brands = ImageFont.truetype('fa-brands-400.ttf', 96)
        fa_solid = ImageFont.truetype('fa-solid-900.ttf', 96)
    except IOError:
        fa_brands = ImageFont.load_default()
        fa_solid = ImageFont.load_default()

    # Draw Title (handling text wrap)
    margin = 80
    max_width = 1200 - 2 * margin

    words = title.split(' ')
    lines = []
    current_line = []
    for word in words:
        current_line.append(word)
        try:
            w = draw.textlength(' '.join(current_line), font=title_font)
        except AttributeError:
            w, _ = draw.textsize(' '.join(current_line), font=title_font)

        if w > max_width:
            current_line.pop()
            lines.append(' '.join(current_line))
            current_line = [word]
    lines.append(' '.join(current_line))

    y_text = 105
    for line in lines:
        draw.text((margin, y_text), line, font=title_font, fill=(255, 255, 255, 255))
        try:
            _, h = draw.textsize(line, font=title_font)
        except AttributeError:
            bbox = draw.textbbox((0, 0), line, font=title_font)
            h = bbox[3] - bbox[1]
        y_text += h + 18

    # Draw separator line
    y_text += 32
    draw.line((margin, y_text, margin + 140, y_text), fill=accent_color, width=10)

    # Draw Author and Socials
    y_bottom = 465
    draw.text((margin, y_bottom), author, font=meta_font, fill=(240, 240, 240, 255))

    social_text = f"X: {twitter}   |   LinkedIn: {linkedin}"
    draw.text((margin, y_bottom + 60), social_text, font=social_font, fill=(180, 190, 210, 255))

    # Draw FontAwesome Icons on right without overlapping text
    if fa_icons:
        icon_x = 1200 - margin - 100
        icon_y = y_bottom - 5
        for icon_data in reversed(fa_icons):
            code = icon_data["code"]
            font_type = icon_data["type"]
            font = fa_brands if font_type == "brands" else fa_solid
            draw.text((icon_x, icon_y), code, font=font, fill=icon_data.get("color", (255, 255, 255, 255)))
            icon_x -= 130

    img.convert('RGB').save(output_path)
    print(f"Saved {output_path}")

articles = [
    {
        "bg": "public/images/k8s_terraform.png",
        "out": "public/images/terraform_state_drift_preview.png",
        "title": "Mastering Terraform State & Drift Management on Google Cloud",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "accent": (123, 66, 188, 255),
        "tint": (90, 40, 160, 255),
        "icons": [
            {"code": "\uf1a0", "type": "brands", "color": (66, 133, 244, 255)}, # Google
            {"code": "\uf023", "type": "solid", "color": (168, 85, 247, 255)}   # Lock / State Security
        ]
    },
    {
        "bg": "public/images/wp_gcp.png",
        "out": "public/images/cloud_storage_preview.png",
        "title": "Google Cloud Storage Fundamentals: Storage Classes, IAM & Lifecycle Rules",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "accent": (56, 189, 248, 255),
        "tint": (20, 100, 220, 255),
        "icons": [
            {"code": "\uf1a0", "type": "brands", "color": (66, 133, 244, 255)}, # Google
            {"code": "\uf1c0", "type": "solid", "color": (56, 189, 248, 255)}   # Database / Storage
        ]
    },
    {
        "bg": "public/images/gke_orchestration.png",
        "out": "public/images/gke_fundamentals_preview.png",
        "title": "Getting Started with Google Kubernetes Engine (GKE): Clusters & Autoscaling",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "accent": (52, 168, 83, 255),
        "tint": (20, 130, 80, 255),
        "icons": [
            {"code": "\uf1a0", "type": "brands", "color": (66, 133, 244, 255)}, # Google
            {"code": "\uf6ff", "type": "solid", "color": (52, 168, 83, 255)}    # Network Wired / Cluster
        ]
    },
    {
        "bg": "public/images/compute_startup.png",
        "out": "public/images/hardware_diagnostics_cloud_preview.png",
        "title": "Automating Hardware Diagnostics: Resurrecting Motherboards with Python & Raspberry Pi",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "accent": (16, 185, 129, 255),
        "tint": (10, 120, 90, 255),
        "icons": [
            {"code": "\uf3e2", "type": "brands", "color": (255, 212, 59, 255)}, # Python
            {"code": "\uf2db", "type": "solid", "color": (16, 185, 129, 255)}   # Microchip
        ]
    },
    {
        "bg": "public/images/k8s_terraform.png",
        "out": "public/images/compose_navigation_preview.png",
        "title": "Mastering Type-Safe Navigation & Cloud-Synced State in Jetpack Compose",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "accent": (139, 92, 246, 255),
        "tint": (70, 50, 180, 255),
        "icons": [
            {"code": "\uf17b", "type": "brands", "color": (61, 220, 132, 255)}, # Android
            {"code": "\uf126", "type": "solid", "color": (139, 92, 246, 255)}   # Code Branch / Route Graph
        ]
    },
    {
        "bg": "public/images/k8s_terraform.png",
        "out": "public/images/k8s_terraform_preview.png",
        "title": "Deploy Kubernetes Load Balancer & Gateway Services with Terraform on GCP",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "icons": [
            {"code": "\uf1a0", "type": "brands", "color": (66, 133, 244, 255)}, # Google
            {"code": "\uf395", "type": "brands", "color": (36, 150, 237, 255)}  # Docker
        ]
    },
    {
        "bg": "public/images/wp_gcp.png",
        "out": "public/images/wp_gcp_preview.png",
        "title": "Deploying a Highly Available Stateless WordPress Architecture on GCP",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "icons": [
            {"code": "\uf1a0", "type": "brands", "color": (66, 133, 244, 255)}, # Google
            {"code": "\uf411", "type": "brands", "color": (33, 117, 155, 255)}  # WordPress
        ]
    },
    {
        "bg": "public/images/gke_orchestration.png",
        "out": "public/images/gke_orchestration_preview.png",
        "title": "Advanced Container Orchestration with GKE, Cloud Service Mesh & GitOps",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "icons": [
            {"code": "\uf395", "type": "brands", "color": (36, 150, 237, 255)}, # Docker
            {"code": "\uf0c2", "type": "solid", "color": (255, 255, 255, 255)}   # Cloud
        ]
    },
    {
        "bg": "public/images/compute_startup.png",
        "out": "public/images/compute_startup_preview.png",
        "title": "Automating Shielded Compute Engine Deployments with Remote Startup Scripts",
        "author": "Mesue Collins Asibong",
        "twitter": "@mesuecollins",
        "linkedin": "in/mesuecollins",
        "icons": [
            {"code": "\uf1a0", "type": "brands", "color": (66, 133, 244, 255)}, # Google
            {"code": "\uf120", "type": "solid", "color": (255, 255, 255, 255)}   # Terminal
        ]
    }
]

for a in articles:
    create_preview_image(
        a["bg"],
        a["out"],
        a["title"],
        a["author"],
        a["twitter"],
        a["linkedin"],
        a.get("icons"),
        a.get("accent", (66, 133, 244, 255)),
        a.get("tint")
    )
