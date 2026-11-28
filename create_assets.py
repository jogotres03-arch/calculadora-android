#!/usr/bin/env python3
"""
Gera ícones e splash screen placeholders para a calculadora Android.
Execute: python create_assets.py
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size=512):
    """Cria ícone da calculadora (512x512)"""
    img = Image.new('RGBA', (size, size), (28, 28, 30, 255))  # #1C1C1E
    draw = ImageDraw.Draw(img)
    
    # Fundo arredondado
    margin = size // 10
    radius = size // 6
    draw.rounded_rectangle(
        [margin, margin, size - margin, size - margin],
        radius=radius,
        fill=(43, 43, 43, 255),  # #2B2B2B
        outline=(255, 149, 0, 255),  # #FF9500
        width=max(4, size // 128)
    )
    
    # Display da calculadora
    display_margin = size // 5
    display_height = size // 3
    draw.rounded_rectangle(
        [display_margin, display_margin, size - display_margin, display_margin + display_height],
        radius=radius // 2,
        fill=(30, 30, 30, 255),  # #1E1E1E
    )
    
    # Números no display
    try:
        font_size = size // 6
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    # "123" no display
    text = "123"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    draw.text(
        (size - display_margin - text_w - size // 20, display_margin + (display_height - text_h) // 2),
        text, fill=(255, 255, 255, 255), font=font
    )
    
    # Botões representativos (4 círculos laranja)
    btn_size = size // 8
    btn_y = display_margin + display_height + size // 10
    btn_colors = [(255, 149, 0), (255, 149, 0), (255, 149, 0), (255, 149, 0)]
    for i, color in enumerate(btn_colors):
        x = size // 2 - (len(btn_colors) * (btn_size + size // 30)) // 2 + i * (btn_size + size // 30)
        draw.ellipse([x, btn_y, x + btn_size, btn_y + btn_size], fill=color + (255,))
    
    return img

def create_presplash(width=1080, height=1920):
    """Cria presplash (tela de carregamento)"""
    img = Image.new('RGBA', (width, height), (28, 28, 30, 255))
    draw = ImageDraw.Draw(img)
    
    # Gradiente sutil no fundo
    for y in range(height):
        alpha = int(30 * (1 - y / height))
        draw.line([(0, y), (width, y)], fill=(255, 149, 0, alpha))
    
    # Ícone central
    icon_size = min(width, height) // 3
    icon_img = create_icon(icon_size)
    icon_x = (width - icon_size) // 2
    icon_y = (height - icon_size) // 2 - height // 10
    img.paste(icon_img, (icon_x, icon_y), icon_img)
    
    # Texto "Calculadora"
    try:
        font_size = min(width, height) // 18
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    text = "Calculadora"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    draw.text(
        ((width - text_w) // 2, icon_y + icon_size + height // 30),
        text, fill=(255, 255, 255, 255), font=font
    )
    
    # Versão
    version_text = "v1.0.0"
    try:
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size // 2)
    except:
        font_small = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), version_text, font=font_small)
    v_w = bbox[2] - bbox[0]
    draw.text(
        ((width - v_w) // 2, icon_y + icon_size + height // 15),
        version_text, fill=(170, 170, 170, 255), font=font_small
    )
    
    return img

def main():
    os.makedirs("assets", exist_ok=True)
    
    print("Gerando icon.png (512x512)...")
    icon = create_icon(512)
    icon.save("icon.png")
    print("✅ icon.png salvo")
    
    print("Gerando presplash.png (1080x1920)...")
    presplash = create_presplash(1080, 1920)
    presplash.save("presplash.png")
    print("✅ presplash.png salvo")
    
    # Também gera tamanhos adicionais para Android
    sizes = [48, 72, 96, 144, 192]
    for size in sizes:
        img = create_icon(size)
        img.save(f"assets/icon-{size}.png")
    print(f"✅ Ícones adicionais salvos em assets/")
    
    print("\n🎉 Assets criados com sucesso!")
    print("   - icon.png (512x512) - ícone do app")
    print("   - presplash.png (1080x1920) - tela de carregamento")
    print("   - assets/icon-*.png - ícones para cada densidade")

if __name__ == "__main__":
    try:
        main()
    except ImportError:
        print("❌ Pillow não instalado. Execute: pip install pillow")
    except Exception as e:
        print(f"❌ Erro: {e}")