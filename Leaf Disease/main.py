
import os
import json
import logging
import base64

from typing import Dict, Optional, List
from dataclasses import dataclass
from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import types

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class DiseaseAnalysisResult:
    disease_detected: bool
    disease_name: Optional[str]
    disease_type: str
    severity: str
    confidence: float
    symptoms: List[str]
    possible_causes: List[str]
    treatment: List[str]
    analysis_timestamp: str = datetime.now().astimezone().isoformat()


class LeafDiseaseDetector:

    MODEL_NAME = "gemini-3.8-flash"

    def __init__(self, api_key=None):
        load_dotenv()

        self.api_key = api_key or os.getenv("GEMINI_API_KEY")

        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(api_key=self.api_key)

        logger.info("Gemini Leaf Disease Detector initialized")

    def create_analysis_prompt(self):

        return """
        Analyze the uploaded image for plant leaf diseases.

        First check whether the image contains a plant leaf.

        If it is not a plant leaf, return:
        {
            "disease_detected": false,
            "disease_name": null,
            "disease_type": "invalid_image",
            "severity": "none",
            "confidence": 0,
            "symptoms": [],
            "possible_causes": [],
            "treatment": ["Upload a clear plant leaf image"]
        }

        If it is a plant leaf, identify:
        1. Plant disease name
        2. Disease category
        3. Severity: mild, moderate, severe or none
        4. Confidence percentage
        5. Visible symptoms
        6. Possible causes
        7. Treatment recommendations

        If the leaf appears healthy, identify it as healthy.

        Return ONLY valid JSON with these fields:
        disease_detected, disease_name, disease_type,
        severity, confidence, symptoms, possible_causes, treatment.

        Do not invent certainty. If the image is unclear,
        explain the uncertainty in the result.
        """

    def analyze_leaf_image_base64(
        self,
        base64_image: str,
        temperature: float = 0.3,
        max_tokens: int = 1024,
        mime_type: str = "image/jpeg"
    ) -> Dict:

        try:
            image_bytes = base64.b64decode(base64_image)

            response = self.client.models.generate_content(
                model=self.MODEL_NAME,
                contents=[
                    self.create_analysis_prompt(),
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=mime_type
                    )
                ],
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                    response_mime_type="application/json"
                )
            )

            disease_data = json.loads(response.text)

            result = DiseaseAnalysisResult(
                disease_detected=bool(
                    disease_data.get("disease_detected", False)
                ),
                disease_name=disease_data.get("disease_name"),
                disease_type=disease_data.get("disease_type", "unknown"),
                severity=disease_data.get("severity", "unknown"),
                confidence=float(disease_data.get("confidence", 0)),
                symptoms=disease_data.get("symptoms", []),
                possible_causes=disease_data.get("possible_causes", []),
                treatment=disease_data.get("treatment", [])
            )

            return result.__dict__

        except Exception as e:
            logger.exception("Gemini image analysis failed")
            raise


if __name__ == "__main__":

    try:
        detector = LeafDiseaseDetector()
        print("Gemini Leaf Disease Detector initialized successfully!")

    except Exception as e:
        print("Error:", str(e))
