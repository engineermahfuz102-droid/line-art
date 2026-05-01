"""
Utility functions for SVG processing, validation, and API interactions.
"""
import re
import time
import hashlib
import logging
from typing import Optional, Dict, Any, Tuple
from functools import lru_cache
import requests
import ollama
import bleach
from cachetools import TTLCache

import config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize cache
svg_cache = TTLCache(
    maxsize=config.CACHE_MAX_SIZE,
    ttl=config.CACHE_TTL_SECONDS
) if config.CACHE_ENABLED else None


# ---------------------------
# Ollama API Functions
# ---------------------------

def check_ollama_status() -> Tuple[bool, Optional[str]]:
    """
    Check if Ollama service is running and return status with message.
    
    Returns:
        Tuple of (is_running: bool, message: Optional[str])
    """
    try:
        response = requests.get(
            f"{config.OLLAMA_BASE_URL}/api/tags",
            timeout=config.OLLAMA_TIMEOUT
        )
        if response.status_code == 200:
            logger.info("Ollama service is running")
            return True, None
        else:
            msg = f"Ollama returned status code {response.status_code}"
            logger.warning(msg)
            return False, msg
    except requests.exceptions.ConnectionError:
        msg = "Cannot connect to Ollama. Is it running? Start with: ollama serve"
        logger.error(msg)
        return False, msg
    except requests.exceptions.Timeout:
        msg = "Ollama connection timed out"
        logger.error(msg)
        return False, msg
    except Exception as e:
        msg = f"Unexpected error checking Ollama: {str(e)}"
        logger.error(msg)
        return False, msg


def get_available_models() -> list[str]:
    """
    Fetch list of available models from Ollama.
    Falls back to config if API call fails.
    
    Returns:
        List of available model names
    """
    try:
        response = requests.get(
            f"{config.OLLAMA_BASE_URL}/api/tags",
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            models = [model['name'].split(':')[0] for model in data.get('models', [])]
            if models:
                logger.info(f"Found {len(models)} available models")
                return models
    except Exception as e:
        logger.warning(f"Could not fetch models from Ollama: {e}")
    
    # Fallback to config
    return config.AVAILABLE_MODELS


def generate_svg_with_retry(
    prompt: str,
    model_name: str,
    max_retries: Optional[int] = None
) -> Tuple[Optional[str], Optional[str]]:
    """
    Generate SVG with retry logic and exponential backoff.
    
    Args:
        prompt: User's animation description
        model_name: Name of the Ollama model to use
        max_retries: Maximum number of retry attempts (uses config default if None)
    
    Returns:
        Tuple of (svg_code: Optional[str], error_message: Optional[str])
    """
    if max_retries is None:
        max_retries = config.OLLAMA_MAX_RETRIES
    
    # Check cache first
    cache_key = generate_cache_key(prompt, model_name)
    if svg_cache is not None and cache_key in svg_cache:
        logger.info(f"Cache hit for prompt: {prompt[:50]}...")
        return svg_cache[cache_key], None
    
    # Get model-specific config
    model_config = config.MODEL_CONFIGS.get(
        model_name,
        config.MODEL_CONFIGS.get(config.DEFAULT_MODEL, {})
    )
    
    for attempt in range(max_retries):
        try:
            logger.info(f"Generating SVG (attempt {attempt + 1}/{max_retries})")
            
            response = ollama.generate(
                model=model_name,
                system=config.SYSTEM_PROMPT,
                prompt=f"Create an SVG animation for: {prompt}",
                options={
                    **model_config,
                    "stop": ["</svg>", "```"]
                }
            )
            
            raw_output = response.get("response", "")
            svg_code = extract_svg(raw_output)
            
            if svg_code:
                # Validate SVG
                is_valid, error = validate_svg(svg_code)
                if is_valid:
                    # Sanitize SVG
                    sanitized_svg = sanitize_svg(svg_code)
                    
                    # Cache the result
                    if svg_cache is not None:
                        svg_cache[cache_key] = sanitized_svg
                    
                    logger.info("SVG generated successfully")
                    return sanitized_svg, None
                else:
                    logger.warning(f"Invalid SVG: {error}")
                    if attempt == max_retries - 1:
                        return None, f"Generated invalid SVG: {error}"
            else:
                logger.warning("Could not extract SVG from response")
                if attempt == max_retries - 1:
                    return None, "Failed to extract valid SVG from AI response"
            
            # Exponential backoff
            if attempt < max_retries - 1:
                delay = config.OLLAMA_RETRY_DELAY * (2 ** attempt)
                logger.info(f"Retrying in {delay} seconds...")
                time.sleep(delay)
                
        except Exception as e:
            logger.error(f"Error generating SVG: {str(e)}")
            if attempt == max_retries - 1:
                return None, f"Error: {str(e)}"
            
            # Exponential backoff
            delay = config.OLLAMA_RETRY_DELAY * (2 ** attempt)
            time.sleep(delay)
    
    return None, "Failed to generate SVG after multiple attempts"


# ---------------------------
# SVG Processing Functions
# ---------------------------

def extract_svg(text: str) -> Optional[str]:
    """
    Extract SVG code from text, handling various formats.
    
    Args:
        text: Raw text that may contain SVG code
    
    Returns:
        Extracted SVG code or None if not found
    """
    # Remove markdown code blocks if present
    text = re.sub(r'```(?:svg|xml)?\s*', '', text)
    text = re.sub(r'```\s*$', '', text)
    
    # Try to find SVG tags
    match = re.search(r'<svg[^>]*>.*?</svg>', text, re.DOTALL | re.IGNORECASE)
    if match:
        svg_code = match.group(0)
        # Ensure proper closing
        if not svg_code.strip().endswith('</svg>'):
            svg_code += '</svg>'
        return svg_code
    
    return None


def validate_svg(svg_code: str) -> Tuple[bool, Optional[str]]:
    """
    Validate SVG code for basic correctness and security.
    
    Args:
        svg_code: SVG code to validate
    
    Returns:
        Tuple of (is_valid: bool, error_message: Optional[str])
    """
    if not svg_code or not svg_code.strip():
        return False, "Empty SVG code"
    
    # Check size
    size_kb = len(svg_code.encode('utf-8')) / 1024
    if size_kb > config.SVG_MAX_SIZE_KB:
        return False, f"SVG too large: {size_kb:.1f}KB (max: {config.SVG_MAX_SIZE_KB}KB)"
    
    # Check for required tags
    if not re.search(r'<svg[^>]*>', svg_code, re.IGNORECASE):
        return False, "Missing <svg> opening tag"
    
    if not re.search(r'</svg>', svg_code, re.IGNORECASE):
        return False, "Missing </svg> closing tag"
    
    # Check for balanced tags (basic check)
    open_tags = len(re.findall(r'<svg[^>]*>', svg_code, re.IGNORECASE))
    close_tags = len(re.findall(r'</svg>', svg_code, re.IGNORECASE))
    if open_tags != close_tags:
        return False, "Unbalanced <svg> tags"
    
    # Check for dangerous patterns
    dangerous_patterns = [
        r'<script',
        r'javascript:',
        r'on\w+\s*=',  # event handlers
        r'<iframe',
        r'<embed',
        r'<object',
    ]
    
    for pattern in dangerous_patterns:
        if re.search(pattern, svg_code, re.IGNORECASE):
            return False, f"Potentially dangerous content detected: {pattern}"
    
    return True, None


def sanitize_svg(svg_code: str) -> str:
    """
    Sanitize SVG code to remove potentially harmful content.
    
    Args:
        svg_code: Raw SVG code
    
    Returns:
        Sanitized SVG code
    """
    # Use bleach to sanitize
    sanitized = bleach.clean(
        svg_code,
        tags=config.SVG_ALLOWED_TAGS,
        attributes=config.SVG_ALLOWED_ATTRIBUTES,
        strip=True
    )
    
    return sanitized


def optimize_svg(svg_code: str) -> str:
    """
    Basic SVG optimization (remove unnecessary whitespace, etc.).
    
    Args:
        svg_code: SVG code to optimize
    
    Returns:
        Optimized SVG code
    """
    # Remove excessive whitespace between tags
    optimized = re.sub(r'>\s+<', '><', svg_code)
    
    # Remove comments
    optimized = re.sub(r'<!--.*?-->', '', optimized, flags=re.DOTALL)
    
    # Normalize whitespace in attributes
    optimized = re.sub(r'\s+', ' ', optimized)
    
    return optimized.strip()


# ---------------------------
# Utility Functions
# ---------------------------

def generate_cache_key(prompt: str, model_name: str) -> str:
    """
    Generate a cache key from prompt and model name.
    
    Args:
        prompt: User's prompt
        model_name: Model name
    
    Returns:
        Cache key (hash)
    """
    key_string = f"{prompt.lower().strip()}:{model_name}"
    return hashlib.md5(key_string.encode()).hexdigest()


def format_error_message(error: str) -> str:
    """
    Format error message for user display.
    
    Args:
        error: Raw error message
    
    Returns:
        Formatted error message
    """
    if "connection" in error.lower():
        return "⚠️ Cannot connect to Ollama. Make sure it's running with: `ollama serve`"
    elif "timeout" in error.lower():
        return "⏱️ Request timed out. The model might be too slow or busy."
    elif "invalid" in error.lower():
        return "❌ Generated invalid SVG. Try rephrasing your prompt."
    else:
        return f"❌ Error: {error}"


def get_svg_info(svg_code: str) -> Dict[str, Any]:
    """
    Extract information about an SVG.
    
    Args:
        svg_code: SVG code
    
    Returns:
        Dictionary with SVG information
    """
    info = {
        "size_bytes": len(svg_code.encode('utf-8')),
        "size_kb": len(svg_code.encode('utf-8')) / 1024,
        "line_count": svg_code.count('\n') + 1,
        "has_animations": bool(re.search(r'<animate', svg_code, re.IGNORECASE)),
        "animation_count": len(re.findall(r'<animate', svg_code, re.IGNORECASE)),
    }
    
    # Extract viewBox if present
    viewbox_match = re.search(r'viewBox=["\']([^"\']+)["\']', svg_code)
    if viewbox_match:
        info["viewBox"] = viewbox_match.group(1)
    
    return info

# Made with Bob
