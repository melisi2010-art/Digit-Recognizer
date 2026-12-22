from io import BytesIO

import numpy as np
from PIL import Image, ImageOps


def preprocess_image(image_bytes: bytes) -> np.ndarray:
    """Convert an uploaded drawing to the normalized 28x28 MNIST input."""
    with Image.open(BytesIO(image_bytes)) as source:
        image = source.convert("RGBA")

    background = Image.new("RGBA", image.size, (0, 0, 0, 255))
    image = Image.alpha_composite(background, image).convert("L")

    if np.asarray(image, dtype=np.uint8).mean() > 127:
        image = ImageOps.invert(image)

    image = image.point(lambda pixel: 255 if pixel > 30 else 0)
    bounding_box = image.getbbox()
    if bounding_box is None:
        raise ValueError("The image does not contain a visible digit.")

    digit = image.crop(bounding_box)
    digit.thumbnail((20, 20), Image.Resampling.LANCZOS)

    canvas = Image.new("L", (28, 28), 0)
    canvas.paste(digit, ((28 - digit.width) // 2, (28 - digit.height) // 2))

    array = np.asarray(canvas, dtype=np.float32) / 255.0
    return array.reshape(1, 28, 28, 1)