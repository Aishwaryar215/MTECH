import streamlit as st
from io import BytesIO
import PyPDF2

class PDFProcessor:
    """Handles PDF text extraction functionality"""
    
    def extract_text(self, uploaded_file):
        """
        Extract text content from uploaded PDF file
        
        Args:
            uploaded_file: Streamlit UploadedFile object
            
        Returns:
            str: Extracted text content
        """
        try:
            # Create BytesIO object from uploaded file
            pdf_bytes = BytesIO(uploaded_file.getvalue())
            
            # Create PDF reader object
            pdf_reader = PyPDF2.PdfReader(pdf_bytes)
            
            # Extract text from all pages
            extracted_text = ""
            total_pages = len(pdf_reader.pages)
            
            for page_num in range(total_pages):
                try:
                    page = pdf_reader.pages[page_num]
                    page_text = page.extract_text()
                    extracted_text += page_text + "\n\n"
                except Exception as page_error:
                    st.warning(f"Could not extract text from page {page_num + 1}: {str(page_error)}")
                    continue
            
            # Clean up the text
            extracted_text = self._clean_text(extracted_text)
            
            return extracted_text
            
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def _clean_text(self, text):
        """
        Clean extracted text by removing excessive whitespace and formatting issues
        
        Args:
            text (str): Raw extracted text
            
        Returns:
            str: Cleaned text
        """
        if not text:
            return ""
        
        # Remove excessive whitespace
        import re
        
        # Replace multiple spaces with single space
        text = re.sub(r' +', ' ', text)
        
        # Replace multiple newlines with double newlines (paragraph separation)
        text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)
        
        # Remove leading/trailing whitespace from each line
        lines = [line.strip() for line in text.split('\n')]
        text = '\n'.join(lines)
        
        # Remove excessive whitespace at the beginning and end
        text = text.strip()
        
        return text
    
    def get_text_stats(self, text):
        """
        Get statistics about the extracted text
        
        Args:
            text (str): Extracted text
            
        Returns:
            dict: Text statistics
        """
        if not text:
            return {
                'character_count': 0,
                'word_count': 0,
                'paragraph_count': 0,
                'estimated_pages': 0
            }
        
        character_count = len(text)
        word_count = len(text.split())
        paragraph_count = len([p for p in text.split('\n\n') if p.strip()])
        estimated_pages = max(1, character_count // 2500)  # Rough estimate
        
        return {
            'character_count': character_count,
            'word_count': word_count,
            'paragraph_count': paragraph_count,
            'estimated_pages': estimated_pages
        }
