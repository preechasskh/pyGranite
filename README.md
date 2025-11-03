# Granite-4.0 WebUI

A modern web interface for IBM's Granite-4.0-H-1B language model with chat capabilities, streaming responses, and advanced configuration options.

## Features

- **Interactive Chat Interface**: Real-time chat with the Granite-4.0-H-1B model
- **Streaming Responses**: Token-by-token streaming for responsive interactions
- **Advanced Controls**: Temperature, top-p, max tokens, and other generation parameters
- **Function Calling**: Support for tool integration (OpenAI schema compatible)
- **Multi-language Support**: Dialogue across 12 languages
- **128K Context Window**: Handle long conversations and documents
- **Modern UI**: Clean, responsive interface built with HTML/CSS/JavaScript

## Model Information

- **Model**: IBM Granite-4.0-H-1B
- **Parameters**: 1.5B active parameters
- **Architecture**: Hybrid transformer with 4 attention + 36 Mamba2 layers
- **Context Length**: 128K tokens
- **Capabilities**: Summarization, classification, Q&A, RAG, code tasks

## Requirements

- Python 3.8+
- CUDA-capable GPU (recommended)
- 8GB+ VRAM
- 16GB+ RAM

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd pyGranite
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the backend server:
```bash
python backend/app.py
```

2. Open your browser and navigate to:
```
http://localhost:8000
```

3. Start chatting with Granite-4.0!

## Configuration

Edit `backend/config.py` to customize:
- Model settings (precision, device)
- Default generation parameters
- Server settings (port, host)

## API Endpoints

- `GET /`: Serve the WebUI
- `POST /api/chat`: Send chat messages
- `POST /api/chat/stream`: Stream chat responses
- `GET /api/model/info`: Get model information
- `POST /api/model/reload`: Reload the model

## Project Structure

```
pyGranite/
├── backend/                        # Backend API
│   ├── __init__.py                # Package initialization
│   ├── app.py                     # FastAPI application (main entry)
│   ├── model_handler.py           # Model loading and inference
│   ├── config.py                  # Configuration settings
│   └── utils.py                   # Utility functions
│
├── frontend/                       # Frontend UI
│   ├── index.html                 # Main WebUI page
│   ├── css/
│   │   └── style.css              # Modern dark theme styling
│   └── js/
│       └── app.js                 # Frontend application logic
│
├── README.md                       # This file - project overview
├── QUICKSTART.md                   # 5-minute quick start guide
├── SETUP.md                        # Detailed installation guide
├── USAGE.md                        # Complete usage guide
├── API.md                          # API documentation
├── PROJECT_OVERVIEW.md             # Technical overview
├── DOCUMENTATION_INDEX.md          # Documentation navigation
├── LICENSE                         # Apache 2.0 license
│
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment config template
├── .gitignore                      # Git ignore rules
│
├── run.bat                         # Windows launcher script
└── run.sh                          # Linux/Mac launcher script
```

## License

This project uses the IBM Granite-4.0-H-1B model which is licensed under Apache 2.0.

## Disclaimer

The model may in some cases produce inaccurate, biased, or unsafe responses. Please conduct appropriate safety testing for your specific use case.
