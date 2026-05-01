"""
Configuration settings for Ollama Motion application.
"""
import os
from typing import List, Dict

# ---------------------------
# Ollama API Configuration
# ---------------------------
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "30"))
OLLAMA_MAX_RETRIES = int(os.getenv("OLLAMA_MAX_RETRIES", "3"))
OLLAMA_RETRY_DELAY = float(os.getenv("OLLAMA_RETRY_DELAY", "1.0"))

# ---------------------------
# Model Configuration
# ---------------------------
AVAILABLE_MODELS: List[str] = [
    "llama3.2",
    "llama3.1",
    "llama3",
    "mistral",
    "codellama",
    "qwen2.5-coder"
]

DEFAULT_MODEL = "llama3.2"

# Model-specific generation parameters
MODEL_CONFIGS: Dict[str, Dict] = {
    "llama3.2": {
        "num_predict": 1000,
        "temperature": 0.2,
        "top_p": 0.9,
    },
    "llama3.1": {
        "num_predict": 1000,
        "temperature": 0.2,
        "top_p": 0.9,
    },
    "llama3": {
        "num_predict": 800,
        "temperature": 0.3,
        "top_p": 0.9,
    },
    "mistral": {
        "num_predict": 800,
        "temperature": 0.2,
        "top_p": 0.95,
    },
    "codellama": {
        "num_predict": 1000,
        "temperature": 0.1,
        "top_p": 0.9,
    },
    "qwen2.5-coder": {
        "num_predict": 1200,
        "temperature": 0.15,
        "top_p": 0.9,
    }
}

# ---------------------------
# SVG Generation Configuration
# ---------------------------
SVG_MAX_SIZE_KB = int(os.getenv("SVG_MAX_SIZE_KB", "500"))
SVG_ALLOWED_TAGS = [
    'svg', 'g', 'path', 'circle', 'rect', 'ellipse', 'line', 'polyline', 
    'polygon', 'text', 'tspan', 'defs', 'linearGradient', 'radialGradient',
    'stop', 'animate', 'animateTransform', 'animateMotion', 'set', 'use',
    'clipPath', 'mask', 'pattern', 'filter', 'feGaussianBlur', 'feOffset',
    'feBlend', 'feColorMatrix', 'title', 'desc'
]

SVG_ALLOWED_ATTRIBUTES = [
    'width', 'height', 'viewBox', 'xmlns', 'fill', 'stroke', 'stroke-width',
    'opacity', 'd', 'cx', 'cy', 'r', 'rx', 'ry', 'x', 'y', 'x1', 'y1', 'x2', 'y2',
    'points', 'transform', 'id', 'class', 'style', 'attributeName', 'from', 'to',
    'dur', 'repeatCount', 'begin', 'end', 'values', 'keyTimes', 'keySplines',
    'calcMode', 'type', 'additive', 'accumulate', 'offset', 'stop-color',
    'stop-opacity', 'gradientUnits', 'gradientTransform', 'spreadMethod',
    'fx', 'fy', 'stdDeviation', 'in', 'in2', 'result', 'mode', 'dx', 'dy'
]

# ---------------------------
# Cache Configuration
# ---------------------------
CACHE_ENABLED = os.getenv("CACHE_ENABLED", "true").lower() == "true"
CACHE_MAX_SIZE = int(os.getenv("CACHE_MAX_SIZE", "100"))
CACHE_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", "3600"))

# ---------------------------
# UI Configuration
# ---------------------------
PAGE_TITLE = "Ollama Motion"
PAGE_ICON = "🎬"
MAX_HISTORY_ITEMS = int(os.getenv("MAX_HISTORY_ITEMS", "10"))

# ---------------------------
# System Prompt
# ---------------------------
SYSTEM_PROMPT = """You are an expert SVG animation engineer specializing in creating smooth, professional animations.

Create advanced animated SVGs using:
- <animate>, <animateTransform>, <animateMotion> elements
- Smooth easing with keySplines for natural motion
- Indefinite looping (repeatCount="indefinite")
- Multiple coordinated objects with staggered timing
- Proper viewBox for responsive scaling

Add physics-like motion effects:
- Bouncing with realistic deceleration
- Gravity effects with acceleration
- Rotation combined with translation
- Scaling effects (grow/shrink)
- Path-based motion for complex trajectories

Technical requirements:
- Use calcMode="spline" for smooth interpolation
- Set appropriate dur (duration) values (2-5 seconds typical)
- Use begin attributes for timing coordination
- Include proper xmlns="http://www.w3.org/2000/svg"
- Set viewBox for scalability (e.g., "0 0 400 400")

CRITICAL RULES:
1. Output ONLY valid, complete SVG code
2. Start with <svg> tag and end with </svg>
3. NO explanations, comments, or markdown
4. NO text before or after the SVG
5. Ensure all tags are properly closed
6. Use semantic, descriptive animation names

Create visually appealing, smooth animations that demonstrate professional motion design principles."""

# ---------------------------
# Animation Presets
# ---------------------------
ANIMATION_PRESETS = {
    "Bouncing Ball": "A colorful ball bouncing with realistic physics and gravity",
    "Rotating Gears": "Three interlocking gears rotating smoothly in sync",
    "Pulsing Heart": "A heart shape that pulses and glows rhythmically",
    "Loading Spinner": "A modern circular loading spinner with smooth rotation",
    "Wave Motion": "Smooth sine wave animation flowing across the canvas",
    "Orbiting Planets": "Planets orbiting around a central sun with different speeds",
    "Growing Tree": "A tree that grows from seed to full size with branches",
    "Morphing Shapes": "Geometric shapes smoothly morphing between forms",
}

# Made with Bob
