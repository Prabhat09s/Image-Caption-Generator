from transformers import BlipProcessor, BlipForConditionalGeneration
from config import MODEL_NAME


def load_caption_model():
    """
    Load pretrained BLIP image caption model
    """

    processor = BlipProcessor.from_pretrained(MODEL_NAME)

    model = BlipForConditionalGeneration.from_pretrained(MODEL_NAME)

    return processor, model