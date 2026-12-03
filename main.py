
from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI, Request, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, field_validator

from translate import load_model, load_tokenizer, translate_text
from config import Config


# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Application lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Loading translation model...")

    config = Config()

    app.state.config = config
    app.state.model = load_model(config)
    app.state.tokenizer = load_tokenizer()

    logger.info("Translation model loaded successfully.")

    yield

    logger.info("Shutting down application...")

    del app.state.model
    del app.state.tokenizer


# FastAPI application
app = FastAPI(
    title="English to Nepali Translator",
    description="Translation API powered by a custom Transformer model.",
    version="1.0.0",
    lifespan=lifespan
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic request model
class TranslationRequest(BaseModel):

    text: str = Field(
        ...,
        title="English Text",
        description="The English sentence to translate into Nepali",
        min_length=1
    )

    @field_validator("text")
    @classmethod
    def validate_text(cls, value):

        if not value.strip():
            raise ValueError(
                "Text cannot be empty or contain only spaces."
            )

        return value.strip()


# HTTP exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):

    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.detail},
        headers=exc.headers
    )


# Pydantic validation exception handler
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "message": "Request validation failed.",
            "errors": exc.errors()
        }
    )


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    logger.exception("Unhandled exception occurred")

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "message": "Internal Server Error",
            "detail": "An unexpected error occurred."
        }
    )


# Translation endpoint
@app.post("/translate", status_code=status.HTTP_200_OK)
def translate(data: TranslationRequest, request: Request):

    translated_text = translate_text(
        data.text,
        request.app.state.model,
        request.app.state.tokenizer,
        request.app.state.config
    )

    if not translated_text.strip():
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Translation could not be generated."
        )

    return {
        "english": data.text,
        "nepali": translated_text
    }
