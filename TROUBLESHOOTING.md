# Troubleshooting Guide

Common issues and their solutions for Granite-4.0 WebUI.

## Import Errors

### "ModuleNotFoundError: No module named 'backend'"

**Problem:** Python cannot find the backend module.

**Solution 1 - Use the launcher scripts (Recommended):**
```bash
# Windows
run.bat

# Linux/Mac
./run.sh
```

The launcher scripts automatically set the correct PYTHONPATH.

**Solution 2 - Set PYTHONPATH manually:**

Windows:
```bash
set PYTHONPATH=%CD%
python backend\app.py
```

Linux/Mac:
```bash
export PYTHONPATH=$PWD
python backend/app.py
```

**Solution 3 - Run from project root:**
Make sure you're in the `H:\pyGranite` directory when running:
```bash
cd H:\pyGranite
python backend/app.py
```

### "ModuleNotFoundError: No module named 'pydantic_settings'"

**Problem:** Missing pydantic-settings package.

**Solution:**
```bash
pip install pydantic-settings
# OR
pip install -r requirements.txt
```

### "ModuleNotFoundError: No module named 'torch'"

**Problem:** Dependencies not installed.

**Solution:**
```bash
pip install -r requirements.txt
```

If you get errors during installation:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Server Startup Issues

### "UnicodeDecodeError: 'charmap' codec can't decode byte"

**Problem:** File encoding issue when reading HTML files.

**Solution:**
This has been fixed in the code. If you still see this error:
1. Make sure you have the latest version of the code
2. Check that `backend/app.py` line 88 includes `encoding='utf-8'`:
   ```python
   return HTMLResponse(content=index_path.read_text(encoding='utf-8'), status_code=200)
   ```

### "Port already in use" / "Address already in use"

**Problem:** Port 8000 is being used by another application.

**Solution 1 - Change port:**
Create `.env` file:
```env
PORT=8001
```

**Solution 2 - Kill existing process:**

Windows:
```bash
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

Linux/Mac:
```bash
lsof -i :8000
kill -9 <PID>
```

### Server starts but can't access UI

**Problem:** Firewall or network issue.

**Solution:**
1. Try `http://127.0.0.1:8000` instead of `localhost`
2. Check firewall settings
3. Make sure you're accessing from the same machine

## Model Loading Issues

### "CUDA out of memory"

**Problem:** GPU doesn't have enough VRAM.

**Solutions:**

**Option 1 - Reduce precision:**
Edit `.env`:
```env
TORCH_DTYPE=float16
```

**Option 2 - Use CPU:**
Edit `.env`:
```env
DEVICE=cpu
TORCH_DTYPE=float32
```

**Option 3 - Clear GPU memory:**
```bash
# Close other GPU applications
# Restart the server
```

**Option 4 - Reduce max tokens:**
In the UI, set Max Tokens to 512 or less.

### "Failed to download model"

**Problem:** Network issues or Hugging Face access problems.

**Solutions:**

**Option 1 - Retry:**
Just try running again - downloads can be resumed.

**Option 2 - Check connection:**
```bash
ping huggingface.co
```

**Option 3 - Manual download:**
```bash
python -c "from transformers import AutoModelForCausalLM; AutoModelForCausalLM.from_pretrained('ibm-granite/granite-4.0-h-1b')"
```

**Option 4 - Set cache directory:**
Edit `.env`:
```env
CACHE_DIR=/path/to/cache
```

### Model loads but generation fails

**Problem:** Configuration or memory issue.

**Solutions:**

**Option 1 - Reload model:**
Click "Reload Model" in the UI.

**Option 2 - Check logs:**
Look at terminal output for error messages.

**Option 3 - Reduce parameters:**
- Lower max_tokens to 256-512
- Set temperature to 0.7
- Try simpler prompts first

## Generation Issues

### Responses are gibberish

**Problem:** Temperature too high or bad parameters.

**Solution:**
Reset to defaults:
- Temperature: 0.7
- Top P: 0.9
- Top K: 50
- Max Tokens: 1024
- Repetition Penalty: 1.0

### Responses cut off mid-sentence

**Problem:** Max tokens too low.

**Solution:**
Increase Max Tokens slider to 2048 or higher.

### Very slow generation

**Problem:** Running on CPU or high max_tokens.

**Solutions:**

**If on CPU:**
This is expected - CPU is 10-30x slower than GPU.
Consider using a GPU or reducing max_tokens.

**If on GPU:**
1. Check if other apps are using GPU
2. Reduce max_tokens to 512-1024
3. Close other GPU applications
4. Check GPU utilization (should be high during generation)

### Repetitive text

**Problem:** Repetition penalty too low.

**Solution:**
Increase Repetition Penalty to 1.2-1.5

## Installation Issues

### "pip install -r requirements.txt" fails

**Problem:** Dependency conflicts or network issues.

**Solutions:**

**Option 1 - Upgrade pip:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Option 2 - Install individually:**
```bash
pip install torch>=2.0.0
pip install transformers>=4.40.0
pip install fastapi>=0.109.0
# ... etc
```

**Option 3 - Use conda:**
```bash
conda create -n granite python=3.10
conda activate granite
pip install -r requirements.txt
```

### Virtual environment issues

**Problem:** venv not activating or not found.

**Solutions:**

**Windows:**
```bash
# Create
python -m venv venv

# Activate
venv\Scripts\activate.bat

# If restricted, run as admin:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Linux/Mac:**
```bash
# Create
python3 -m venv venv

# Activate
source venv/bin/activate

# If permission denied:
chmod +x venv/bin/activate
```

## Performance Issues

### High memory usage

**Problem:** Model and context consuming RAM/VRAM.

**Solutions:**
1. Click "Clear Chat" to reset context
2. Reload model to clear memory
3. Reduce max_tokens
4. Close other applications

### UI not responsive

**Problem:** Browser or server overload.

**Solutions:**
1. Refresh browser page
2. Clear browser cache
3. Try different browser
4. Check server logs for errors

## Frontend Issues

### UI doesn't load / blank page

**Problem:** Frontend files not found or served.

**Solutions:**

**Check file structure:**
```bash
# Should exist:
frontend/index.html
frontend/css/style.css
frontend/js/app.js
```

**Check browser console:**
Press F12 in browser and check for errors.

**Try direct access:**
```
http://localhost:8000/static/index.html
```

### Streaming not working

**Problem:** Browser or network issue.

**Solutions:**
1. Disable streaming in settings (uncheck "Enable Streaming")
2. Try different browser
3. Check browser console for errors
4. Clear browser cache

## Platform-Specific Issues

### Windows - "python not found"

**Solution:**
1. Install Python from python.org
2. Check "Add to PATH" during installation
3. Use `py` instead of `python`:
```bash
py -m venv venv
```

### Linux - Permission denied

**Solution:**
```bash
chmod +x run.sh
chmod +x venv/bin/activate
```

### Mac - SSL certificate errors

**Solution:**
```bash
# Install certificates
/Applications/Python\ 3.x/Install\ Certificates.command
```

## Getting More Help

If none of these solutions work:

1. **Check the logs:**
   - Look at terminal output
   - Note exact error messages

2. **Verify installation:**
   ```bash
   python --version  # Should be 3.8+
   pip list | grep torch
   pip list | grep transformers
   ```

3. **Test components:**
   ```bash
   # Test Python imports
   python -c "import torch; print(torch.__version__)"
   python -c "import transformers; print(transformers.__version__)"
   python -c "import fastapi; print(fastapi.__version__)"
   ```

4. **Check system resources:**
   - GPU: `nvidia-smi` (if CUDA available)
   - CPU: Task Manager / Activity Monitor
   - RAM: Available memory
   - Disk: Free space (need ~10GB)

5. **Start fresh:**
   ```bash
   # Delete venv and reinstall
   rm -rf venv
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate
   pip install -r requirements.txt
   ```

6. **Check documentation:**
   - [SETUP.md](SETUP.md) - Installation guide
   - [QUICKSTART.md](QUICKSTART.md) - Quick start
   - [README.md](README.md) - Overview

7. **Verify model page:**
   Visit: https://huggingface.co/ibm-granite/granite-4.0-h-1b

8. **Report issue:**
   If you found a bug, open an issue with:
   - Exact error message
   - Steps to reproduce
   - System info (OS, Python version, GPU)
   - Logs from terminal

---

**Still stuck?** Double-check that you're following steps exactly as written in [QUICKSTART.md](QUICKSTART.md).
