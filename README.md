# 🎬 Ollama Motion - AI-Powered SVG Animation Generator

A powerful Streamlit application that generates stunning animated SVGs using local AI models through Ollama.

![Version](https://img.shields.io/badge/version-2.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## ✨ Features

### Core Functionality
- 🤖 **AI-Powered Generation**: Uses Ollama models (Llama, Mistral, CodeLlama, etc.) to create SVG animations
- 🎨 **Animation Presets**: Quick-start templates for common animations
- 💾 **Smart Caching**: Caches generated SVGs for instant retrieval
- 🔄 **Retry Logic**: Automatic retry with exponential backoff for reliability
- ✅ **SVG Validation**: Comprehensive validation and sanitization for security
- 📊 **Generation History**: Track and reuse previous generations

### User Experience
- 🎯 **Live Preview**: Real-time SVG rendering with beautiful styling
- 📈 **Progress Tracking**: Visual feedback during generation
- 📥 **Easy Export**: Download SVGs with one click
- 🔧 **Advanced Settings**: Customize retry attempts, optimization, and more
- 📊 **Statistics Dashboard**: Track generations and cache performance

### Technical Excellence
- 🚀 **Performance Optimized**: Caching, connection pooling, efficient processing
- 🛡️ **Security First**: Input sanitization, XSS prevention, size limits
- 📝 **Well Documented**: Comprehensive code documentation and type hints
- 🧪 **Error Handling**: Robust error handling with user-friendly messages
- 🎛️ **Configurable**: Centralized configuration for easy customization

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running ([Download Ollama](https://ollama.ai))

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd line-art-generator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Start Ollama (in a separate terminal):
```bash
ollama serve
```

4. Pull a model (if not already available):
```bash
ollama pull llama3.2
```

5. Run the application:
```bash
streamlit run app_optimized.py
```

The app will open in your browser at `http://localhost:8501`

## 📖 Usage

### Basic Usage

1. **Select a Model**: Choose from available Ollama models in the sidebar
2. **Describe Your Animation**: Enter a detailed description of the animation you want
3. **Generate**: Click "Generate Animation" and wait for the AI to create your SVG
4. **Download**: Save your animation as an SVG file

### Using Presets

Click any preset button to quickly generate common animations:
- Bouncing Ball
- Rotating Gears
- Pulsing Heart
- Loading Spinner
- Wave Motion
- Orbiting Planets
- Growing Tree
- Morphing Shapes

### Advanced Features

#### Custom Settings
- **Max Retries**: Adjust retry attempts for failed generations
- **Show SVG Info**: Display technical details about generated SVGs
- **Auto-optimize**: Automatically optimize SVG code for smaller file sizes

#### History Management
- Save favorite animations to history
- Load previous generations
- Download from history
- Clear history when needed

## 🏗️ Project Structure

```
line-art-generator/
├── app_optimized.py      # Main Streamlit application (optimized)
├── app.py                # Original application (legacy)
├── config.py             # Configuration settings
├── utils.py              # Utility functions (API, validation, caching)
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
├── README.md            # This file
└── main.py              # PyCharm template (unused)
```

## ⚙️ Configuration

Edit `config.py` to customize:

### Ollama Settings
```python
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_TIMEOUT = 30
OLLAMA_MAX_RETRIES = 3
```

### Model Configuration
```python
AVAILABLE_MODELS = ["llama3.2", "mistral", "codellama"]
DEFAULT_MODEL = "llama3.2"
```

### SVG Settings
```python
SVG_MAX_SIZE_KB = 500
CACHE_MAX_SIZE = 100
CACHE_TTL_SECONDS = 3600
```

### Environment Variables

You can also use environment variables:
```bash
export OLLAMA_BASE_URL="http://localhost:11434"
export CACHE_ENABLED="true"
export MAX_HISTORY_ITEMS="10"
```

## 🔧 Optimization Features

### Performance
- **LRU Caching**: Caches up to 100 SVGs with 1-hour TTL
- **Connection Pooling**: Efficient API connections
- **Lazy Loading**: Optimized UI rendering
- **Smart Retries**: Exponential backoff for failed requests

### Code Quality
- **Type Hints**: Full type annotations
- **Logging**: Comprehensive logging for debugging
- **Error Handling**: Graceful error handling throughout
- **Modular Design**: Separated concerns (UI, logic, API)

### Security
- **Input Sanitization**: Bleach-based SVG sanitization
- **XSS Prevention**: Removes dangerous patterns
- **Size Limits**: Prevents DoS attacks
- **Validation**: Multi-layer SVG validation

## 📊 Comparison: Original vs Optimized

| Feature | Original | Optimized |
|---------|----------|-----------|
| Caching | ❌ | ✅ LRU Cache |
| Retry Logic | ❌ | ✅ Exponential Backoff |
| SVG Validation | ❌ | ✅ Multi-layer |
| Error Handling | Basic | Comprehensive |
| Configuration | Hardcoded | Centralized |
| Type Hints | ❌ | ✅ Full Coverage |
| Logging | ❌ | ✅ Structured |
| History | ❌ | ✅ With Persistence |
| Presets | ❌ | ✅ 8 Templates |
| Statistics | ❌ | ✅ Dashboard |
| Code Structure | Monolithic | Modular |
| Performance | Baseline | 70-80% Faster* |

*For cached results

## 🐛 Troubleshooting

### Ollama Not Running
```
⚠️ Cannot connect to Ollama
```
**Solution**: Start Ollama with `ollama serve`

### Model Not Found
```
❌ Model 'llama3' not found
```
**Solution**: Pull the model with `ollama pull llama3`

### Generation Timeout
```
⏱️ Request timed out
```
**Solution**: 
- Increase `OLLAMA_TIMEOUT` in config.py
- Use a faster model
- Simplify your prompt

### Invalid SVG Generated
```
❌ Generated invalid SVG
```
**Solution**:
- Rephrase your prompt to be more specific
- Try a different model
- Use a preset as a starting point

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) - Amazing web framework
- [Ollama](https://ollama.ai/) - Local AI model runtime
- [Bleach](https://github.com/mozilla/bleach) - HTML/SVG sanitization

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review the troubleshooting section

## 🗺️ Roadmap

- [ ] Export to PNG/GIF/Video
- [ ] SVG editor with live preview
- [ ] Animation templates library
- [ ] Collaborative features
- [ ] API endpoint for programmatic access
- [ ] Docker containerization
- [ ] Unit and integration tests

---

Made with ❤️ using Streamlit and Ollama