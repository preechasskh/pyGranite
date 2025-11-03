# Quick Start Guide

Get Granite-4.0 WebUI running in under 5 minutes!

## Prerequisites Check

Do you have Python 3.8+?
```bash
python --version
```

If not, download from: https://www.python.org/downloads/

## Installation (3 steps)

### Step 1: Setup Virtual Environment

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

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This will take 2-5 minutes.

### Step 3: Run!

**Option A - Use the launcher:**

Windows: Double-click `run.bat`

Linux/Mac:
```bash
chmod +x run.sh
./run.sh
```

**Option B - Run directly:**

```bash
python backend/app.py
```

## Access the UI

Open your browser to:
```
http://localhost:8000
```

## First Launch

⏳ **First time only:** The model will download (~3GB, 5-15 minutes)

Subsequent launches are fast (~30 seconds)

## Try It Out

1. Type a message in the text box
2. Click "Send" or press Enter
3. Watch the AI respond!

**Example prompts:**
- "Write a Python function to calculate factorial"
- "Explain quantum computing in simple terms"
- "Summarize the history of computers"

## Adjust Settings

Left sidebar has controls for:
- **Temperature** - Higher = more creative
- **Max Tokens** - Response length
- **Top P/K** - Response diversity

Start with defaults, experiment later!

## Need Help?

- **Won't start?** → See [SETUP.md](SETUP.md)
- **How to use?** → See [USAGE.md](USAGE.md)
- **API usage?** → See [API.md](API.md)
- **Overview?** → See [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)

## Troubleshooting Quick Fixes

**"ModuleNotFoundError"**
```bash
pip install -r requirements.txt
```

**"Port already in use"**
Edit `.env` file (or create from `.env.example`):
```env
PORT=8001
```

**"CUDA out of memory"**
CPU mode works too! In `.env`:
```env
DEVICE=cpu
TORCH_DTYPE=float32
```

**Still stuck?**
Check the terminal output for error messages.

## What's Next?

✅ Read [USAGE.md](USAGE.md) for tips and best practices
✅ Explore [API.md](API.md) for programmatic access
✅ Check settings sidebar for parameter tuning

---

**That's it! You're ready to chat with Granite-4.0!** 🎉
