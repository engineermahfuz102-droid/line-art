"""
Ollama Motion - SVG Animation Generator (Groq Version)
Uses Groq API for cloud-based AI generation (FREE & FAST!)
"""
import streamlit as st
import re
import os
from groq import Groq

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(
    page_title="Ollama Motion - Groq",
    page_icon="🎬",
    layout="centered"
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
        font-size: 20px;
    }
    .svg-container {
        display: flex;
        justify-content: center;
        align-items: center;
        background-color: #1a1c24;
        border-radius: 20px;
        padding: 20px;
        border: 1px solid #30363d;
        min-height: 400px;
        overflow: hidden;
    }
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.5; }
        100% { opacity: 1; }
    }
    .loading-text {
        animation: pulse 1.5s infinite;
        color: #60a5fa;
        font-family: monospace;
        text-align: center;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------
# Helper Functions
# ---------------------------

def extract_svg(text):
    """Extract the <svg>...</svg> from AI output."""
    # Remove markdown code blocks if present
    text = re.sub(r'```(?:svg|xml)?\s*', '', text)
    text = re.sub(r'```\s*$', '', text)
    
    # Try to find SVG tags
    match = re.search(r"<svg.*?</svg>", text, re.DOTALL)
    if match:
        return match.group(0)
    return None

def generate_svg_groq(prompt, api_key, model_name="llama-3.1-70b-versatile"):
    """Generate animated SVG code from Groq."""
    system_prompt = """You are an expert SVG animation engineer.

Create advanced animated SVGs using:
- <animate>, <animateTransform>
- easing (keySplines)
- indefinite looping
- multiple objects interacting

Add physics-like motion:
- bouncing
- gravity effect
- rotation + translation
- scaling effects

Smooth timing: calcMode="spline"

CRITICAL RULES:
1. Output ONLY valid, complete SVG code
2. Start with <svg> tag and end with </svg>
3. NO explanations, comments, or markdown
4. NO text before or after the SVG
5. Ensure all tags are properly closed
6. Include xmlns="http://www.w3.org/2000/svg"
7. Set viewBox for scalability (e.g., "0 0 400 400")"""

    try:
        client = Groq(api_key=api_key)
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": f"Create an SVG animation for: {prompt}\n\nOutput ONLY the SVG code, nothing else."
                }
            ],
            model=model_name,
            temperature=0.2,
            max_tokens=2000,
        )
        
        return chat_completion.choices[0].message.content
    except Exception as e:
        return None, str(e)

# ---------------------------
# UI
# ---------------------------

st.title("🎬 Ollama Motion (Groq Edition)")
st.markdown("Generate stunning animated SVGs using **FREE** Groq AI")

# API Key input
api_key = st.text_input(
    "🔑 Enter your Groq API Key",
    type="password",
    help="Get your free API key from https://console.groq.com/"
)

if not api_key:
    st.info("👆 Please enter your Groq API key to continue. Get one free at https://console.groq.com/")
    st.stop()

# Model selector
model_name = st.selectbox(
    "Choose Model",
    [
        "llama-3.1-70b-versatile",
        "llama-3.1-8b-instant", 
        "mixtral-8x7b-32768",
        "gemma2-9b-it"
    ],
    help="Llama 3.1 70B is recommended for best results"
)

# Animation presets
st.subheader("🎨 Quick Start Presets")
presets = {
    "Bouncing Ball": "A colorful ball bouncing with realistic physics and gravity",
    "Rotating Gears": "Three interlocking gears rotating smoothly in sync",
    "Pulsing Heart": "A heart shape that pulses and glows rhythmically",
    "Loading Spinner": "A modern circular loading spinner with smooth rotation",
}

preset_cols = st.columns(4)
for idx, (preset_name, preset_prompt) in enumerate(presets.items()):
    with preset_cols[idx % 4]:
        if st.button(preset_name, key=f"preset_{idx}"):
            st.session_state.selected_preset = preset_prompt

# User input prompt
default_prompt = st.session_state.get("selected_preset", "")
if "selected_preset" in st.session_state:
    del st.session_state.selected_preset

user_prompt = st.text_area(
    "Describe your animation",
    value=default_prompt,
    placeholder="e.g., A bouncing ball with realistic physics and colorful trail",
    height=100
)

# Generate button
if st.button("Generate Animation", type="primary"):
    if not user_prompt.strip():
        st.error("Please enter a description for your animation")
    else:
        with st.spinner("🤖 AI is creating your animation..."):
            raw_output = generate_svg_groq(user_prompt, api_key, model_name)
            
            if isinstance(raw_output, tuple):
                # Error occurred
                st.error(f"❌ Error: {raw_output[1]}")
            else:
                svg_code = extract_svg(raw_output)
                
                if svg_code:
                    st.session_state["svg"] = svg_code
                    st.success("✅ Animation generated successfully!")
                else:
                    st.error("Failed to extract SVG. Try rephrasing your prompt.")
                    with st.expander("View raw output"):
                        st.code(raw_output)

# ---------------------------
# Live Preview
# ---------------------------

if "svg" in st.session_state:
    st.markdown("### 🎬 Live Preview")
    st.components.v1.html(
        f"""
        <div class="svg-container">
            {st.session_state["svg"]}
        </div>
        """,
        height=450,
    )
    
    # Download button
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "⬇️ Download SVG",
            st.session_state["svg"],
            file_name="animation.svg",
            mime="image/svg+xml"
        )
    
    with col2:
        if st.button("📋 View Code"):
            st.code(st.session_state["svg"], language="xml")

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #64748b; padding: 20px;">
        <p>Powered by <a href="https://groq.com/" target="_blank">Groq</a> - Free & Fast AI</p>
        <p style="font-size: 12px;">Get your free API key at <a href="https://console.groq.com/" target="_blank">console.groq.com</a></p>
    </div>
""", unsafe_allow_html=True)

# Made with Bob
