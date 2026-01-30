from huggingface_hub import InferenceClient

client = InferenceClient(
    model="stabilityai/stable-diffusion-xl-base-1.0",
    token=""
)

image = client.text_to_image(
    """
    A professional recruitment poster background.

    COMPOSITION RULE (VERY IMPORTANT):
    - Left 35% of the image is a clean, empty solid-color panel
    - Right 65% contains a young professional working on a laptop
    - Subject strictly positioned on the RIGHT side
    - Left panel has smooth gradient or plain light background
    - Clear visual separation between left panel and right image

    STYLE:
    - Corporate startup environment
    - Soft blue, white, and grey color palette
    - Minimal, modern, clean lighting

    STRICT RULES:
    - No text
    - No letters
    - No numbers
    - No typography
    - No logos
    - No watermark

    High quality, poster-ready composition
    """
)

image.save("out.png")
