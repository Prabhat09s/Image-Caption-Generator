from PIL import Image


def load_image(image_path):
    """
    Load image and convert to RGB format
    """

    image = Image.open(image_path).convert("RGB")

    return image