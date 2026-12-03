# English to Nepali Translator API

An English-to-Nepali translation API built using a custom Transformer architecture implemented with PyTorch.

## Features

- Custom Transformer model
- SentencePiece tokenization
- Beam search decoding
- Repeated phrase filtering
- FastAPI REST API
- Pydantic request validation
- CORS middleware
- Application lifespan management
- Docker support (ready-to-run image on Docker Hub)

## Tech Stack

- Python
- PyTorch
- FastAPI
- Pydantic
- SentencePiece
- Docker

## Project Structure

```text
FastApi/
├── checkpoints/
├── config.py
├── decoder.py
├── encoder.py
├── layers.py
├── main.py
├── transformer.py
├── translate.py
├── tokenizer.model
├── index.html
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Quick Start with Docker (Recommended)

The Docker image already includes the trained model, so nothing else is needed.

Docker Hub: https://hub.docker.com/r/aalokyadav/fastapi-translator

```bash
docker run -p 8000:8000 aalokyadav/fastapi-translator:latest
```

API documentation:

```text
http://localhost:8000/docs
```

To use the web page, open `index.html` in your browser. It sends requests to `http://localhost:8000/translate`.

If port 8000 is already in use on your machine, change the left number, for example `-p 8001:8000`, and update the URL in `index.html`.

## Build the Docker Image Yourself

The checkpoint is not included in this Git repository, so first place the trained `best_model.pt` inside the `checkpoints/` directory. Then:

```bash
docker build -t fastapi-translator .
docker run -p 8000:8000 fastapi-translator
```

Note: the image is large (several GB) because it includes PyTorch with CUDA support.

## Run Without Docker

Clone the repository:

```bash
git clone https://github.com/Aalok376/English-to-Nepali-Translator-API.git
cd FastApi
```

Create and activate a virtual environment:

```bash
python -m venv myEnv
```

Windows PowerShell:

```powershell
.\myEnv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Model Checkpoint

Place the trained `best_model.pt` checkpoint inside the `checkpoints/` directory.

The checkpoint is not included in this Git repository.

### Run the API

```bash
uvicorn main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Translation Endpoint

**POST** `/translate`

Request:

```json
{
    "text": "The file could not be opened."
}
```

Response:

```json
{
    "english": "The file could not be opened.",
    "nepali": "..."
}
```