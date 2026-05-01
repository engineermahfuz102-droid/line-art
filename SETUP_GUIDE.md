# 🚀 Setup Guide - Running Ollama Motion on Your Machine

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8 or higher
- ✅ pip (Python package manager)
- ✅ Ollama installed

## Step-by-Step Setup

### Step 1: Check Python Installation

Open PowerShell or Command Prompt and run:
```powershell
python --version
```

You should see something like `Python 3.8.x` or higher. If not, download Python from [python.org](https://www.python.org/downloads/).

### Step 2: Install Ollama (if not already installed)

1. Download Ollama from: https://ollama.ai/download
2. Install it on your Windows machine
3. Ollama will start automatically after installation

To verify Ollama is installed:
```powershell
ollama --version
```

### Step 3: Pull an AI Model

You need at least one AI model. Pull one with:
```powershell
ollama pull llama3.2
```

This will download the Llama 3.2 model (~2GB). Wait for it to complete.

To see all available models:
```powershell
ollama list
```

### Step 4: Install Python Dependencies

Navigate to your project directory in PowerShell:
```powershell
cd c:\Users\New\Desktop\Projects\line-art-generator
```

Install all required packages:
```powershell
pip install -r requirements.txt
```

This will install:
- streamlit (web framework)
- ollama (AI model client)
- requests (HTTP library)
- bleach (security/sanitization)
- lxml (XML processing)
- cachetools (caching)
- python-dotenv (environment variables)

### Step 5: Start Ollama Service

Open a **NEW** PowerShell window and run:
```powershell
ollama serve
```

Keep this window open! Ollama needs to run in the background.

You should see:
```
Ollama is running
```

### Step 6: Run the Optimized Application

In your **ORIGINAL** PowerShell window (in the project directory), run:
```powershell
streamlit run app_optimized.py
```

The application will start and automatically open in your default browser at:
```
http://localhost:8501
```

## 🎉 You're Ready!

The application should now be running. You'll see:
- ✅ Green "Ollama is running" message in the sidebar
- 🎨 Animation presets at the top
- ✍️ Text area to describe your animation
- 🎬 Generate button

## Quick Test

1. Click on the **"Bouncing Ball"** preset
2. Click **"Generate Animation"**
3. Wait 5-10 seconds
4. See your animated SVG!

## Troubleshooting

### Problem: "Ollama is not running"

**Solution:**
1. Open a new PowerShell window
2. Run: `ollama serve`
3. Keep that window open
4. Refresh your browser

### Problem: "Model not found"

**Solution:**
```powershell
ollama pull llama3.2
```

### Problem: "Module not found" errors

**Solution:**
```powershell
pip install -r requirements.txt --upgrade
```

### Problem: Port 8501 already in use

**Solution:**
```powershell
# Stop any running Streamlit apps
# Then run with a different port:
streamlit run app_optimized.py --server.port 8502
```

### Problem: Slow generation

**Solutions:**
- Use a smaller model (mistral instead of llama3)
- Simplify your prompt
- Check if your computer has enough RAM (8GB+ recommended)

## Running the Original Version

To compare with the original app:
```powershell
streamlit run app.py
```

## Stopping the Application

1. In the PowerShell window running Streamlit, press `Ctrl+C`
2. In the PowerShell window running Ollama, press `Ctrl+C`

## Running Tests (Optional)

To run the unit tests:
```powershell
pytest test_utils.py -v
```

## Configuration (Optional)

To customize settings, edit `config.py`:
- Change default model
- Adjust cache size
- Modify timeout values
- Add more animation presets

## Tips for Best Results

1. **Be Specific**: "A red bouncing ball with gravity effect" is better than "ball"
2. **Use Presets**: Start with presets and modify them
3. **Try Different Models**: Some models are better at certain animations
4. **Cache Works**: Identical prompts load instantly from cache
5. **Save to History**: Save animations you like for later

## System Requirements

### Minimum
- CPU: Dual-core processor
- RAM: 8GB
- Storage: 5GB free space
- OS: Windows 10/11

### Recommended
- CPU: Quad-core processor
- RAM: 16GB
- Storage: 10GB free space
- GPU: Optional (Ollama can use GPU if available)

## Next Steps

1. ✅ Generate your first animation
2. 📚 Try all the presets
3. ✍️ Create custom animations
4. 💾 Save favorites to history
5. 📥 Download SVG files
6. 🎨 Use in your projects!

## Getting Help

If you encounter issues:
1. Check this guide's troubleshooting section
2. Review `README.md` for detailed documentation
3. Check Ollama documentation: https://ollama.ai/docs
4. Verify all prerequisites are met

## Useful Commands Reference

```powershell
# Check Python version
python --version

# Check pip version
pip --version

# Install dependencies
pip install -r requirements.txt

# Update dependencies
pip install -r requirements.txt --upgrade

# Check Ollama version
ollama --version

# List installed models
ollama list

# Pull a model
ollama pull llama3.2

# Start Ollama service
ollama serve

# Run optimized app
streamlit run app_optimized.py

# Run original app
streamlit run app.py

# Run tests
pytest test_utils.py -v

# Stop Streamlit
Ctrl+C (in the terminal)
```

---

**Ready to create amazing animations!** 🎬✨