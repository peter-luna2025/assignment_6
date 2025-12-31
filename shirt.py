import sys
from PIL import Image, ImageOps

def apply_shirt(input_file, output_file):
    # Open input image
    img = Image.open(input_file)

    # Open shirt overlay (must be PNG with transparency)
    shirt = Image.open("shirt.png")

    # Resize input image to match shirt size
    img = ImageOps.fit(img, shirt.size)

    # Paste shirt on top using transparency mask
    img.paste(shirt, (0, 0), shirt)

    # JPG requires RGB
    if img.mode != "RGB":
        img = img.convert("RGB")

    # Save final JPG
    img.save(output_file)
    print(f"Saved: {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python shirt.py <input_image> <output_image>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    apply_shirt(input_file, output_file)
