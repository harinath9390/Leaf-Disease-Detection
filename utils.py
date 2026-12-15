"""
Base64 Image Test for Leaf Disease Detection
===========================================

This script demonstrates how to send base64 image data directly to the detector.
"""

import json
import sys,os
import base64
from pathlib import Path

# Add the Leaf Disease directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "Leaf Disease"))

try:
    from main import LeafDiseaseDetector
except ImportError as e:
    print(f'{{"error": "Could not import LeafDiseaseDetector: {str(e)}"}}')
    sys.exit(1)


def test_with_base64_data(
    base64_image_string: str,
    mime_type: str = "image/jpeg"
):
    try:
        detector = LeafDiseaseDetector()

        result = detector.analyze_leaf_image_base64(
            base64_image_string,
            mime_type=mime_type
        )

        return result

    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def convert_image_to_base64_and_test(
    image_bytes: bytes,
    mime_type: str = "image/jpeg"
):
    try:
        if not image_bytes:
            return None

        base64_string = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        return test_with_base64_data(
            base64_string,
            mime_type
        )

    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def main():
    """Test with base64 conversion"""
    image_path = "Media/brown-spot-4 (1).jpg"
    convert_image_to_base64_and_test(image_path)


if __name__ == "__main__":
    main()
