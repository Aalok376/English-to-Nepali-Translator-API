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

## Model Checkpoint

The trained checkpoint (`best_model.pt`) is **not stored in this GitHub repository** because of its size.

You can get it in either of these ways:

- **Use the Docker image (easiest):** the checkpoint is already included inside `aalokyadav/fastapi-translator` on Docker Hub, so no extra download is needed.
- **Extract it from the Docker image:** if you want the file for running without Docker:

  ```bash
  docker create --name tmp aalokyadav/fastapi-translator:latest
  docker cp tmp:/app/checkpoints/best_model.pt ./checkpoints/best_model.pt
  docker rm tmp
  ```

Without Docker, the file must be at `checkpoints/best_model.pt`.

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

Note: the image is large (several GB) because it includes PyTorch with CUDA support.

## Build the Docker Image Yourself

First get `best_model.pt` into the `checkpoints/` folder (see **Model Checkpoint** above), then:

```bash
docker build -t fastapi-translator .
docker run -p 8000:8000 fastapi-translator
```
## Run with GPU (Optional)

If you have an NVIDIA GPU (and Docker Desktop with GPU support or the NVIDIA Container Toolkit), run:

```bash
docker run --gpus all -p 8000:8000 aalokyadav/fastapi-translator:latest
```

Without `--gpus all`, the API still works, just on CPU.

To check that the container sees the GPU:

```bash
docker exec translator python -c "import torch; print(torch.cuda.is_available())"
```

It should print `True`.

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

Make sure `checkpoints/best_model.pt` is in place (see **Model Checkpoint** above), then run the API:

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