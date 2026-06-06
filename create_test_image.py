#!/usr/bin/env python3
"""
Create a simple test image for testing
"""

from PIL import Image
import numpy as np

def create_test_image():
    """Create a simple test image"""
    # Create a simple 100x100 RGB image
    img_array = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    img = Image.fromarray(img_array, 'RGB')
    
    # Save as JPEG
    img.save('test_image.jpg', 'JPEG')
    print("Test image created: test_image.jpg")
    return 'test_image.jpg'

if __name__ == "__main__":
    create_test_image()
