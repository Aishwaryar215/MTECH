import streamlit as st
import os
import base64
from io import BytesIO
import pandas as pd
try:
    import plotly.graph_objects as go
    import plotly.express as px
    import matplotlib.pyplot as plt
    import seaborn as sns
    VISUALIZATION_AVAILABLE = True
except ImportError:
    VISUALIZATION_AVAILABLE = False
from utils.pdf_processor import PDFProcessor
from utils.ai_client import OpenRouterClient
from utils.prompt_templates import BLUEPRINT_PROMPT
from utils.diagram_generator import create_comparison_charts, display_comparison_table, enhance_blueprint_with_diagrams

# Configure page
st.set_page_config(
    page_title="Research Paper to Software Blueprint",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="collapsed"
)



def main():
    # Clean and minimal purple theme CSS
    st.markdown("""
    <style>
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #fdfcff 0%, #f8f6ff 50%, #ffffff 100%);
    }
    
    /* Main container styling */
    .main .block-container {
        padding: 2rem 1rem;
        max-width: 1200px;
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        background: white;
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 4px 20px rgba(139, 92, 246, 0.1);
        border: 1px solid #f0ebff;
    }
    
    /* Card styling */
    .feature-card {
        background: white;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(139, 92, 246, 0.08);
        border: 1px solid #f0ebff;
        margin-bottom: 1.5rem;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(139, 92, 246, 0.15);
    }
    
    /* Typography */
    h1 {
        color: #6b46c1;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
    }
    
    h2 {
        color: #7c3aed;
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    h3 {
        color: #8b5cf6;
        font-weight: 600;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #8b5cf6 0%, #a78bfa 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.3);
        transition: all 0.2s ease;
        width: 100%;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #7c3aed 0%, #8b5cf6 100%);
        box-shadow: 0 6px 20px rgba(139, 92, 246, 0.4);
        transform: translateY(-1px);
    }
    
    /* Input styling */
    .stTextInput > div > div > input {
        border: 2px solid #e9d5ff;
        border-radius: 12px;
        background-color: white;
        padding: 0.75rem;
        font-size: 1rem;
        transition: all 0.2s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #8b5cf6;
        box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.1);
        outline: none;
    }
    
    /* File uploader styling */
    .stFileUploader {
        background: white;
        border-radius: 16px;
        border: 2px dashed #d1c4e9;
        padding: 2rem;
        text-align: center;
        transition: all 0.2s ease;
    }
    
    .stFileUploader:hover {
        border-color: #8b5cf6;
        background-color: #fdfcff;
    }
    
    /* Progress bar styling */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #8b5cf6, #a78bfa);
        border-radius: 10px;
    }
    
    /* Alert styling */
    .stAlert {
        border-radius: 12px;
        border: none;
        box-shadow: 0 2px 10px rgba(139, 92, 246, 0.1);
    }
    
    /* Expander styling */
    .stExpander {
        background: white;
        border: 1px solid #f0ebff;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(139, 92, 246, 0.05);
        margin-bottom: 1rem;
    }
    
    /* Code block styling */
    .stMarkdown pre {
        background: #fdfcff;
        border: 1px solid #f0ebff;
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 4px solid #8b5cf6;
        font-family: 'JetBrains Mono', monospace;
    }
    
    /* Stats styling */
    .stats-container {
        display: flex;
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .stat-item {
        background: linear-gradient(135deg, #8b5cf6 0%, #a78bfa 100%);
        color: white;
        padding: 1rem;
        border-radius: 12px;
        text-align: center;
        flex: 1;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.2);
    }
    
    /* Hide default streamlit elements */
    .stDeployButton {display: none;}
    </style>
    """, unsafe_allow_html=True)
    
    # Header section
    st.markdown("""
    <div class="main-header">
        <h1>📋 Research Paper to SRS Blueprint</h1>
        <p style="color: #6b7280; font-size: 1.1rem; margin: 1rem 0 0 0;">
            Transform research papers into comprehensive software development blueprints with AI-powered analysis
        </p>
        <div class="stats-container">
            <div class="stat-item">
                <div style="font-size: 1.5rem; font-weight: bold;">Free</div>
                <div style="font-size: 0.9rem; opacity: 0.9;">Google Gemini 2.0</div>
            </div>
            <div class="stat-item">
                <div style="font-size: 1.5rem; font-weight: bold;">AI-Powered</div>
                <div style="font-size: 0.9rem; opacity: 0.9;">Visual Diagrams</div>
            </div>
            <div class="stat-item">
                <div style="font-size: 1.5rem; font-weight: bold;">Complete</div>
                <div style="font-size: 0.9rem; opacity: 0.9;">Tech Stack</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # API Key Section
    st.markdown("""
    <div class="feature-card">
        <h2>🔑 API Configuration</h2>
        <p style="color: #6b7280; margin-bottom: 1rem;">Choose your preferred AI model - all are free with your OpenRouter API key</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Model selection
    col1, col2 = st.columns([2, 2])
    with col1:
        selected_model = st.selectbox(
            "AI Model",
            options=[
                "google/gemini-2.0-flash-exp:free",
                "meta-llama/llama-3.2-3b-instruct:free", 
                "microsoft/phi-3-mini-128k-instruct:free",
                "huggingface/zephyr-7b-beta:free"
            ],
            index=0,  # Default to Google Gemini
            format_func=lambda x: {
                "google/gemini-2.0-flash-exp:free": "Google Gemini 2.0 Flash (Most Detailed)",
                "meta-llama/llama-3.2-3b-instruct:free": "Meta Llama 3.2 3B",
                "microsoft/phi-3-mini-128k-instruct:free": "Microsoft Phi-3 Mini",
                "huggingface/zephyr-7b-beta:free": "Hugging Face Zephyr 7B"
            }.get(x, x),
            help="Google Gemini provides the most detailed blueprints. Switch models if you hit rate limits."
        )
    
    with col2:
        st.markdown('<div style="height: 8px;"></div>', unsafe_allow_html=True)  # Spacer
        if st.button("🔄 Clear Session & Reset", type="secondary", use_container_width=True):
            # Clear session state to reset everything
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    
    # API key input with button
    col3, col4 = st.columns([4, 1])
    with col3:
        api_key = st.text_input(
            "Enter your OpenRouter API Key",
            type="password",
            value=os.getenv("OPENROUTER_API_KEY", ""),
            placeholder="sk-or-v1-...",
            help="Get your free API key at openrouter.ai",
            label_visibility="collapsed"
        )
    
    with col4:
        key_submitted = st.button("Save Key", type="secondary", use_container_width=True)
    
    # Handle API key submission
    if key_submitted and api_key:
        os.environ["OPENROUTER_API_KEY"] = api_key
        st.success("API key saved successfully!")
    elif key_submitted and not api_key:
        st.error("Please enter an API key")
    
    if api_key:
        os.environ["OPENROUTER_API_KEY"] = api_key
    
    # Upload Section
    st.markdown("""
    <div class="feature-card">
        <h2>📄 Upload Research Paper</h2>
        <p style="color: #6b7280; margin-bottom: 1rem;">Upload your PDF research paper to generate a comprehensive software blueprint</p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type="pdf",
        help="Upload a research paper in PDF format",
        label_visibility="collapsed"
    )
    
    if uploaded_file is not None:
        st.markdown("""
        <div class="feature-card" style="background: linear-gradient(135deg, #f0fdf4 0%, #f8f9fa 100%); border-color: #a7f3d0;">
            <p style="color: #065f46; margin: 0; font-weight: 600;">
                ✅ File uploaded successfully: <strong>{}</strong> ({} bytes)
            </p>
        </div>
        """.format(uploaded_file.name, len(uploaded_file.getvalue())), unsafe_allow_html=True)
        
        # Process button
        if st.button("🚀 Generate Software Blueprint", type="primary", use_container_width=True):
            if not api_key:
                st.error("⚠️ Please enter your OpenRouter API key above to continue.")
                st.stop()
            
            # Initialize processors with selected model
            pdf_processor = PDFProcessor()
            ai_client = OpenRouterClient(api_key)
            
            # Processing section with card
            with st.container():
                st.markdown("""
                <div class="feature-card">
                    <h3>🔄 Processing Your Research Paper</h3>
                </div>
                """, unsafe_allow_html=True)
                
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    # Step 1: Extract text from PDF
                    status_text.markdown("**📄 Extracting text from PDF...**")
                    progress_bar.progress(25)
                    
                    extracted_text = pdf_processor.extract_text(uploaded_file)
                    
                    if not extracted_text.strip():
                        st.error("❌ No text could be extracted from the PDF. Please ensure the PDF contains readable text.")
                        st.stop()
                    
                    status_text.markdown(f"**✅ Extracted {len(extracted_text):,} characters from the PDF**")
                    
                    # Step 2: Send to AI for analysis
                    status_text.markdown("**🤖 Generating blueprint with AI...**")
                    progress_bar.progress(75)
                    
                    blueprint = ai_client.generate_blueprint(extracted_text, model=selected_model)
                    
                    progress_bar.progress(100)
                    status_text.markdown("**🎉 Blueprint generation complete!**")
                    
                    # Store in session state for display
                    st.session_state.blueprint = blueprint
                    st.session_state.paper_title = uploaded_file.name
                    
                    # Clear progress indicators after a moment
                    import time
                    time.sleep(1)
                    progress_bar.empty()
                    status_text.empty()
                    
                except Exception as e:
                    error_msg = str(e)
                    if "Rate limit exceeded" in error_msg:
                        st.error("🕒 Rate limit reached. The free API has usage limits. Please wait a few minutes and try again, or consider upgrading your OpenRouter plan for higher limits.")
                    else:
                        st.error(f"❌ Error: {error_msg}")
                    progress_bar.empty()
                    status_text.empty()
    
    # Results section
    if hasattr(st.session_state, 'blueprint') and st.session_state.blueprint:
        # Blueprint header
        st.markdown("""
        <div class="feature-card">
            <h2>📋 Generated Software Blueprint</h2>
            <p style="color: #6b7280; margin: 0.5rem 0;">
                <strong>Source Paper:</strong> {}
            </p>
        </div>
        """.format(st.session_state.paper_title), unsafe_allow_html=True)
        
        # Download button
        blueprint_text = st.session_state.blueprint
        b64 = base64.b64encode(blueprint_text.encode()).decode()
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(
                f'<div style="text-align: center;"><a href="data:text/markdown;base64,{b64}" '
                f'download="software_blueprint.md" style="background: linear-gradient(135deg, #8b5cf6 0%, #a78bfa 100%); '
                f'color: white; padding: 0.75rem 2rem; border-radius: 12px; text-decoration: none; '
                f'font-weight: 600; display: inline-block; box-shadow: 0 4px 15px rgba(139, 92, 246, 0.3);">'
                f'📥 Download Blueprint</a></div>',
                unsafe_allow_html=True
            )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Enhance blueprint with visual diagrams
        enhanced_blueprint = enhance_blueprint_with_diagrams(blueprint_text)
        
        # Display enhanced blueprint with better formatting
        blueprint_sections = enhanced_blueprint.split('##')
        
        for i, section in enumerate(blueprint_sections):
            if section.strip():
                if i == 0:
                    # Introduction text in a card
                    st.markdown(f"""
                    <div class="feature-card">
                        {section.strip()}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    # Section with header
                    lines = section.strip().split('\n', 1)
                    section_title = lines[0].strip()
                    section_content = lines[1] if len(lines) > 1 else ""
                    
                    # Create expandable sections for better organization
                    with st.expander(f"## {section_title}", expanded=False):
                        st.markdown(section_content, unsafe_allow_html=True)
        
    else:
        st.info("Upload a research paper above to generate your software blueprint")

if __name__ == "__main__":
    main()
