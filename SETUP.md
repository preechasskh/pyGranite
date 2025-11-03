# Setup Guide for Granite-4.0 WebUI

## Prerequisites

### Hardware Requirements
- **GPU**: NVIDIA GPU with CUDA support (recommended)
  - Minimum 8GB VRAM for optimal performance
  - 4GB VRAM minimum (may require reduced precision)
- **RAM**: 16GB+ recommended
- **Storage**: ~10GB for model and dependencies

### Software Requirements
- Python 3.8 or higher
- CUDA 11.8+ (if using GPU)
- Git (for cloning)

## Installation Steps

### 1. Clone or Download

If using git:
```bash
git clone <your-repo-url>
cd pyGranite
```

Or download and extract the ZIP file to `H:\pyGranite`

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- PyTorch (with CUDA support if available)
- Transformers (Hugging Face)
- FastAPI and Uvicorn
- Other required packages

### 4. Verify CUDA (GPU Users)

Check if PyTorch can access your GPU:

```bash
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}'); print(f'Device: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else \"CPU\"}')"
```

Expected output (GPU):
```
CUDA available: True
Device: NVIDIA GeForce RTX 3080
```

### 5. First Run

Start the server:

```bash
python backend/app.py
```

**First Launch Notes:**
- The model will be downloaded from Hugging Face (~3GB)
- Download location: `~/.cache/huggingface/` by default
- This may take 5-15 minutes depending on your internet speed
- Subsequent launches will be much faster

You should see:
```
INFO:     Starting Granite-4.0 WebUI...
INFO:     Loading model: ibm-granite/granite-4.0-h-1b
INFO:     Using CUDA device: ...
INFO:     Loading tokenizer...
INFO:     Loading model (this may take a few minutes)...
INFO:     Model loaded successfully!
INFO:     Server ready!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 6. Access the WebUI

Open your browser and navigate to:
```
http://localhost:8000
```

## Configuration

### Environment Variables

Create a `.env` file in the project root for custom settings:

```env
# Server
HOST=0.0.0.0
PORT=8000
DEBUG=True

# Model
MODEL_NAME=ibm-granite/granite-4.0-h-1b
DEVICE=cuda
TORCH_DTYPE=bfloat16

# Generation Defaults
DEFAULT_MAX_TOKENS=1024
DEFAULT_TEMPERATURE=0.7
DEFAULT_TOP_P=0.9
```

### Model Precision Options

Edit `backend/config.py` or use environment variables:

- `bfloat16`: Best quality, requires modern GPU (default)
- `float16`: Good quality, wider GPU support
- `float32`: CPU mode or older GPUs (slower)

### CPU-Only Mode

If you don't have a CUDA GPU, set:

```env
DEVICE=cpu
TORCH_DTYPE=float32
```

**Note:** CPU inference will be slower (~10-30x)

## Troubleshooting

### Issue: CUDA Out of Memory

**Solution:**
1. Reduce `max_tokens` in the UI (try 512 or 256)
2. Use `float16` instead of `bfloat16`
3. Close other GPU applications
4. Reduce batch size (already set to 1)

### Issue: Model Download Fails

**Solution:**
1. Check internet connection
2. Verify Hugging Face is accessible
3. Try manual download:
```bash
python -c "from transformers import AutoModelForCausalLM; AutoModelForCausalLM.from_pretrained('ibm-granite/granite-4.0-h-1b')"
```

### Issue: Import Errors

**Solution:**
```bash
pip install --upgrade transformers torch accelerate
```

### Issue: Port Already in Use

**Solution:**
Change port in `.env`:
```env
PORT=8001
```

### Issue: Slow Generation

**Possible Causes:**
1. Running on CPU (use GPU if available)
2. Temperature too high (try 0.7)
3. Max tokens too high (try 512-1024)
4. Other applications using GPU

## Performance Tips

### For Best Performance:
1. Use CUDA-enabled GPU
2. Use `bfloat16` or `float16` precision
3. Close unnecessary applications
4. Use reasonable `max_tokens` (512-2048)
5. Enable streaming for responsive feel

### For Low-Resource Systems:
1. Set `DEVICE=cpu`
2. Use `float32` precision
3. Reduce `max_tokens` to 256-512
4. Disable streaming
5. Close other applications

## Updating

To update the project:

```bash
git pull origin main
pip install --upgrade -r requirements.txt
```

To update just the model:

```bash
rm -rf ~/.cache/huggingface/hub/models--ibm-granite--granite-4.0-h-1b
python backend/app.py
```

## Uninstall

1. Deactivate virtual environment: `deactivate`
2. Delete project folder: `rm -rf pyGranite`
3. (Optional) Delete model cache: `rm -rf ~/.cache/huggingface/`

## Support

For issues:
1. Check this guide first
2. Review logs in the terminal
3. Check [Hugging Face model page](https://huggingface.co/ibm-granite/granite-4.0-h-1b)
4. Open an issue on GitHub

## Next Steps

Once running:
1. Try different generation parameters
2. Experiment with system prompts
3. Test different use cases (coding, Q&A, summarization)
4. Monitor GPU memory usage
5. Adjust settings for your hardware
