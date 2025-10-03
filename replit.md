# Research Paper to Software Blueprint Generator

## Overview

This application is a Streamlit-based tool that transforms research papers into comprehensive software product blueprints using AI analysis. Users upload PDF research papers, and the system generates detailed technical specifications including implementation plans, technology recommendations, software architecture descriptions, database designs, and interactive visual diagrams. The tool serves as a bridge between academic research and practical software development by providing actionable blueprints with visual documentation for turning research concepts into real-world applications.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Streamlit Framework**: Single-page web application with a simplified, centered layout
- **Single-column Design**: Streamlined interface with inline configuration and main content area
- **File Upload Interface**: Direct PDF upload functionality with drag-and-drop support
- **Real-time Processing**: Interactive feedback during PDF processing and AI analysis
- **Visual Diagram Support**: Built-in Mermaid diagram rendering for enhanced blueprint visualization
- **Custom Styling**: CSS enhancements for improved code block and diagram presentation

### Backend Processing Pipeline
- **PDF Text Extraction**: PyPDF2-based processing that handles multi-page documents with error recovery
- **AI Integration**: OpenRouter API client for accessing Google Gemini 2.0 Flash (free model)
- **Template-based Prompting**: Enhanced structured prompt system that ensures consistent blueprint generation with visual diagrams
- **Diagram Generation**: Automated Mermaid diagram creation for architecture, database design, flow charts, and development timelines
- **Modular Design**: Separated concerns with dedicated utilities for PDF processing, AI communication, and prompt management

### Data Flow Architecture
1. **Document Ingestion**: PDF upload and text extraction with page-by-page processing
2. **Content Preprocessing**: Text cleaning and formatting for optimal AI analysis
3. **AI Analysis**: Enhanced structured prompting system that generates comprehensive blueprints with visual diagrams
4. **Output Generation**: Markdown-formatted blueprints with multiple sections including Mermaid diagrams for:
   - Implementation flow charts
   - Software architecture diagrams
   - Database ER diagrams
   - Use case diagrams
   - Development timeline Gantt charts

### Configuration Management
- **Environment-based API Key Storage**: Secure handling of OpenRouter API credentials
- **Sidebar Configuration Panel**: User-friendly interface for API key management
- **Dynamic Environment Updates**: Runtime configuration changes without application restart

### Error Handling and Resilience
- **Graceful PDF Processing**: Page-level error handling that continues processing despite individual page failures
- **API Error Management**: Comprehensive error handling for AI service communications
- **User Feedback**: Clear error messages and processing status updates

## External Dependencies

### AI Services
- **OpenRouter API**: Primary AI service integration using Google Gemini 2.0 Flash (free model) for cost-effective blueprint generation
- **Multiple Model Support**: Flexible architecture supporting various AI models through OpenRouter's unified interface
- **Enhanced Prompt Engineering**: Template-based prompting system that includes specific instructions for generating Mermaid diagrams

### Document Processing
- **PyPDF2**: Core PDF text extraction library for handling research paper documents
- **Streamlit File Handling**: Built-in file upload and processing capabilities

### Web Framework
- **Streamlit**: Complete web application framework providing UI components, session management, and deployment capabilities
- **Python Standard Libraries**: Core functionality for environment management, HTTP requests, and JSON processing

### Development Dependencies
- **requests**: HTTP client for AI API communications
- **json**: Data serialization for API payload formatting
- **os**: Environment variable management for secure credential handling
- **base64/BytesIO**: File handling and processing utilities