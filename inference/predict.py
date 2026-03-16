from inference.caption_model import load_caption_model
from utils.image_loader import load_image


def generate_caption(image_path):
    """
    Generate caption for the given image
    """

    processor, model = load_caption_model()

    image = load_image(image_path)

    inputs = processor(image, return_tensors="pt")

    output = model.generate(**inputs)

    caption = processor.decode(output[0], skip_special_tokens=True)

    return caption