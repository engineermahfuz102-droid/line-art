"""
Ollama Motion - Optimized SVG Animation Generator
A Streamlit application that generates animated SVGs using Ollama AI models.
"""
import streamlit as st
import time
from datetime import datetime
from typing import Optional

import config
import utils

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(
    page_title=config.PAGE_TITLE,
    page_icon=config.PAGE_ICON,
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---------------------------
# Custom CSS
# ---------------------------
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stTextInput input {
        font-size: 18px;
    }
    .svg-container {
        display: flex;
        justify-content: center;
        align-items: center;
        background: linear-gradient(135deg, #1a1c24 0%, #2d3748 100%);
        border-radius: 20px;
        padding: 30px;
        border: 2px solid #30363d;
        min-height: 450px;
        overflow: hidden;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .loading-text {
        animation: pulse 1.5s infinite;
        color: #60a5fa;
        font-family: 'Courier New', monospace;
        text-align: center;
        margin-top: 20px;
        font-size: 16px;
    }
    .info-box {
        background-color: #1e293b;
        border-left: 4px solid #3b82f6;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .success-box {
        background-color: #064e3b;
        border-left: 4px solid #10b981;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .warning-box {
        background-color: #451a03;
        border-left: 4px solid #f59e0b;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .preset-button {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 8px;
        padding: 10px;
        margin: 5px;
        cursor: pointer;
        transition: all 0.3s;
    }
    .preset-button:hover {
        background-color: #334155;
        border-color: #3b82f6;
    }
    .stat-card {
        background-color: #1e293b;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        border: 1px solid #334155;
    }
    .stat-value {
        font-size: 24px;
        font-weight: bold;
        color: #3b82f6;
    }
    .stat-label {
        font-size: 12px;
        color: #94a3b8;
        text-transform: uppercase;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------
# Session State Initialization
# ---------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "current_svg" not in st.session_state:
    st.session_state.current_svg = None

if "generation_count" not in st.session_state:
    st.session_state.generation_count = 0

if "cache_hits" not in st.session_state:
    st.session_state.cache_hits = 0

# ---------------------------
# Sidebar
# ---------------------------
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Check Ollama status
    is_running, error_msg = utils.check_ollama_status()
    
    if is_running:
        st.markdown('<div class="success-box">✅ Ollama is running</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="warning-box">⚠️ {error_msg}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Model selection
    st.subheader("🤖 Model Selection")
    available_models = utils.get_available_models()
    
    model_name = st.selectbox(
        "Choose AI Model",
        available_models,
        index=0 if config.DEFAULT_MODEL not in available_models else available_models.index(config.DEFAULT_MODEL),
        help="Select the Ollama model to use for generation"
    )
    
    # Model info
    if model_name in config.MODEL_CONFIGS:
        model_config = config.MODEL_CONFIGS[model_name]
        st.caption(f"Tokens: {model_config['num_predict']} | Temp: {model_config['temperature']}")
    
    st.markdown("---")
    
    # Advanced settings
    with st.expander("🔧 Advanced Settings"):
        max_retries = st.slider(
            "Max Retries",
            min_value=1,
            max_value=5,
            value=config.OLLAMA_MAX_RETRIES,
            help="Number of retry attempts if generation fails"
        )
        
        show_svg_info = st.checkbox(
            "Show SVG Info",
            value=True,
            help="Display technical information about generated SVG"
        )
        
        auto_optimize = st.checkbox(
            "Auto-optimize SVG",
            value=True,
            help="Automatically optimize SVG code"
        )
    
    st.markdown("---")
    
    # Statistics
    st.subheader("📊 Statistics")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{st.session_state.generation_count}</div>
            <div class="stat-label">Generated</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{st.session_state.cache_hits}</div>
            <div class="stat-label">Cache Hits</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Clear history
    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.history = []
        st.session_state.current_svg = None
        st.rerun()

# ---------------------------
# Main Content
# ---------------------------
st.title(f"{config.PAGE_ICON} {config.PAGE_TITLE}")
st.markdown("Generate stunning animated SVGs using AI")

# ---------------------------
# Animation Presets
# ---------------------------
st.subheader("🎨 Quick Start Presets")

preset_cols = st.columns(4)
preset_items = list(config.ANIMATION_PRESETS.items())

for idx, (preset_name, preset_prompt) in enumerate(preset_items):
    col_idx = idx % 4
    with preset_cols[col_idx]:
        if st.button(preset_name, key=f"preset_{idx}", use_container_width=True):
            st.session_state.selected_preset = preset_prompt
            st.rerun()

st.markdown("---")

# ---------------------------
# User Input
# ---------------------------
st.subheader("✍️ Describe Your Animation")

# Use preset if selected
default_prompt = st.session_state.get("selected_preset", "")
if default_prompt:
    del st.session_state.selected_preset

user_prompt = st.text_area(
    "Animation Description",
    value=default_prompt,
    placeholder="e.g., A bouncing ball with realistic physics and colorful trail",
    height=100,
    help="Describe the animation you want to create. Be specific about motion, colors, and effects."
)

# Generation controls
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    generate_button = st.button(
        "🎬 Generate Animation",
        type="primary",
        use_container_width=True,
        disabled=not user_prompt.strip() or not is_running
    )

with col2:
    if st.session_state.current_svg:
        regenerate_button = st.button(
            "🔄 Regenerate",
            use_container_width=True,
            disabled=not is_running
        )
    else:
        regenerate_button = False

with col3:
    if st.session_state.current_svg:
        if st.button("💾 Save to History", use_container_width=True):
            if len(st.session_state.history) >= config.MAX_HISTORY_ITEMS:
                st.session_state.history.pop(0)
            
            st.session_state.history.append({
                "prompt": user_prompt,
                "svg": st.session_state.current_svg,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "model": model_name
            })
            st.success("Saved to history!")

# ---------------------------
# Generation Logic
# ---------------------------
if generate_button or regenerate_button:
    if not user_prompt.strip():
        st.error("Please enter a description for your animation")
    else:
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Step 1: Preparing
            status_text.markdown('<div class="loading-text">🎨 Preparing generation...</div>', unsafe_allow_html=True)
            progress_bar.progress(20)
            time.sleep(0.3)
            
            # Step 2: Generating
            status_text.markdown('<div class="loading-text">🤖 AI is creating your animation...</div>', unsafe_allow_html=True)
            progress_bar.progress(40)
            
            start_time = time.time()
            svg_code, error = utils.generate_svg_with_retry(
                user_prompt,
                model_name,
                max_retries=max_retries
            )
            generation_time = time.time() - start_time
            
            progress_bar.progress(80)
            
            if svg_code:
                # Step 3: Processing
                status_text.markdown('<div class="loading-text">✨ Optimizing SVG...</div>', unsafe_allow_html=True)
                
                if auto_optimize:
                    svg_code = utils.optimize_svg(svg_code)
                
                progress_bar.progress(100)
                status_text.empty()
                progress_bar.empty()
                
                # Store in session state
                st.session_state.current_svg = svg_code
                st.session_state.generation_count += 1
                
                # Check if it was a cache hit
                cache_key = utils.generate_cache_key(user_prompt, model_name)
                if utils.svg_cache and cache_key in utils.svg_cache:
                    st.session_state.cache_hits += 1
                
                st.success(f"✅ Animation generated in {generation_time:.2f}s!")
                
            else:
                progress_bar.empty()
                status_text.empty()
                st.error(utils.format_error_message(error or "Unknown error"))
                
        except Exception as e:
            progress_bar.empty()
            status_text.empty()
            st.error(f"❌ Unexpected error: {str(e)}")

# ---------------------------
# Live Preview
# ---------------------------
if st.session_state.current_svg:
    st.markdown("---")
    st.subheader("🎬 Live Preview")
    
    # Display SVG
    st.components.v1.html(
        f"""
        <div class="svg-container">
            {st.session_state.current_svg}
        </div>
        """,
        height=500,
    )
    
    # SVG Information
    if show_svg_info:
        svg_info = utils.get_svg_info(st.session_state.current_svg)
        
        info_cols = st.columns(4)
        with info_cols[0]:
            st.metric("Size", f"{svg_info['size_kb']:.1f} KB")
        with info_cols[1]:
            st.metric("Lines", svg_info['line_count'])
        with info_cols[2]:
            st.metric("Animations", svg_info['animation_count'])
        with info_cols[3]:
            st.metric("Has ViewBox", "Yes" if "viewBox" in svg_info else "No")
    
    # Download options
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.download_button(
            "⬇️ Download SVG",
            st.session_state.current_svg,
            file_name=f"animation_{int(time.time())}.svg",
            mime="image/svg+xml",
            use_container_width=True
        )
    
    with col2:
        if st.button("📋 Copy to Clipboard", use_container_width=True):
            st.code(st.session_state.current_svg, language="xml")

# ---------------------------
# History Section
# ---------------------------
if st.session_state.history:
    st.markdown("---")
    st.subheader("📚 Generation History")
    
    for idx, item in enumerate(reversed(st.session_state.history)):
        with st.expander(f"🎬 {item['prompt'][:50]}... - {item['timestamp']}"):
            st.caption(f"Model: {item['model']}")
            
            # Preview
            st.components.v1.html(
                f"""
                <div class="svg-container" style="min-height: 300px;">
                    {item['svg']}
                </div>
                """,
                height=350,
            )
            
            # Actions
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Load This", key=f"load_{idx}"):
                    st.session_state.current_svg = item['svg']
                    st.rerun()
            
            with col2:
                st.download_button(
                    "Download",
                    item['svg'],
                    file_name=f"animation_{idx}.svg",
                    mime="image/svg+xml",
                    key=f"download_{idx}"
                )

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #64748b; padding: 20px;">
        <p>Made with ❤️ using Streamlit and Ollama</p>
        <p style="font-size: 12px;">Tip: Use specific descriptions for better results!</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Made with Bob
