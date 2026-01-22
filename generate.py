import torch
from PIL import Image
import numpy as np
import os
import uuid

def generate_art(image_size=256):
    # Generate random noise using torch
    noise = torch.rand(3, image_size, image_size)

    # Convert to NumPy
    img_array = noise.permute(1, 2, 0).numpy()
    img_array = (img_array * 255).astype(np.uint8)

    # Convert to image
    image = Image.fromarray(img_array)

    # Create output folder if not exists
    os.makedirs("static", exist_ok=True)

    # Save image
    filename = f"art_{uuid.uuid4().hex}.png"
    path = os.path.join("static", filename)
    image.save(path)

    return filename