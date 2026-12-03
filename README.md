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

## Tech Stack

- Python
- PyTorch
- FastAPI
- Pydantic
- SentencePiece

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
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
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

## Model Checkpoint

Place the trained `best_model.pt` checkpoint inside the `checkpoints/` directory.

The checkpoint is not included in this Git repository.

## Run the API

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
