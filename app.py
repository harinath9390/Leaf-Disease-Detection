
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
import logging

from utils import convert_image_to_base64_and_test

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Leaf Disease Detection API",
    version="1.0.0"
)


@app.post("/disease-detection-file")
async def disease_detection_file(file: UploadFile = File(...)):

    try:
        logger.info("Received image file")

        contents = await file.read()

        result = convert_image_to_base64_and_test(
            contents,
            file.content_type or "image/jpeg"
        )

        if result is None:
            raise HTTPException(
                status_code=500,
                detail="Failed to process image"
            )

        logger.info("Disease detection completed")

        return JSONResponse(content=result)

    except HTTPException:
        raise

    except Exception as e:
        logger.exception("Disease detection error")

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.get("/")
async def root():

    return {
        "message": "Leaf Disease Detection API",
        "version": "1.0.0",
        "status": "Running"
    }
