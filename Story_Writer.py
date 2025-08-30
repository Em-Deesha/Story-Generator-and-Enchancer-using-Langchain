import os
import warnings
from typing import List, Dict, Any
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.chat_models import init_chat_model
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.schema import BaseOutputParser
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

# Suppress warnings
warnings.filterwarnings('ignore')

# Load environment variables
load_dotenv()

class StoryWriter:
    def __init__(self):
        """Initialize the StoryWriter with both OpenAI and Gemini models"""
        self.openai_model = init_chat_model("gpt-4", model_provider="openai")
        self.gemini_model = init_chat_model("gemini-2.0-flash-exp", model_provider="google_genai")
        
        # Initialize chains
        self._setup_chains()
    
    def _setup_chains(self):
        """Setup all the LLM chains for different story writing tasks"""
        
        # Story Generation Chain
        story_prompt = PromptTemplate(
            input_variables=["genre", "theme", "character", "setting", "tone"],
            template="""
            You are a master storyteller. Create an engaging and creative story based on the following parameters:
            
            Genre: {genre}
            Theme: {theme}
            Main Character: {character}
            Setting: {setting}
            Tone: {tone}
            
            Write a compelling story that:
            - Has a clear beginning, middle, and end
            - Includes vivid descriptions and engaging dialogue
            - Maintains consistent tone and style
            - Is approximately 500-800 words
            
            Story:
            """
        )
        self.story_chain = LLMChain(
            llm=self.openai_model,
            prompt=story_prompt,
            output_parser=StrOutputParser()
        )
        
        # Story Enhancement Chain
        enhance_prompt = PromptTemplate(
            input_variables=["story", "enhancement_type"],
            template="""
            You are a professional story editor. Enhance the following story by focusing on {enhancement_type}:
            
            Original Story:
            {story}
            
            Please enhance the story by:
            - Improving {enhancement_type}
            - Adding more detail and depth
            - Maintaining the original plot and characters
            - Making it more engaging and polished
            
            Enhanced Story:
            """
        )
        self.enhance_chain = LLMChain(
            llm=self.gemini_model,
            prompt=enhance_prompt,
            output_parser=StrOutputParser()
        )
        
        # Character Development Chain
        character_prompt = PromptTemplate(
            input_variables=["character_name", "character_type", "story_context"],
            template="""
            Create a detailed character profile for a story:
            
            Character Name: {character_name}
            Character Type: {character_type}
            Story Context: {story_context}
            
            Please provide:
            1. Physical Description
            2. Personality Traits
            3. Background/History
            4. Motivations and Goals
            5. Strengths and Weaknesses
            6. Character Arc Potential
            
            Character Profile:
            """
        )
        self.character_chain = LLMChain(
            llm=self.openai_model,
            prompt=character_prompt,
            output_parser=StrOutputParser()
        )
        
        # Plot Twist Chain
        twist_prompt = PromptTemplate(
            input_variables=["story_summary", "twist_type"],
            template="""
            You are a creative plot developer. Add an interesting plot twist to this story:
            
            Story Summary:
            {story_summary}
            
            Twist Type: {twist_type}
            
            Create a plot twist that:
            - Is unexpected but logical
            - Adds depth to the story
            - Changes the direction meaningfully
            - Maintains story coherence
            
            Plot Twist:
            """
        )
        self.twist_chain = LLMChain(
            llm=self.gemini_model,
            prompt=twist_prompt,
            output_parser=StrOutputParser()
        )
        
        # Story Analysis Chain
        analysis_prompt = PromptTemplate(
            input_variables=["story"],
            template="""
            Analyze the following story and provide insights:
            
            Story:
            {story}
            
            Please analyze:
            1. Story Structure (beginning, middle, end)
            2. Character Development
            3. Themes and Messages
            4. Writing Style and Techniques
            5. Strengths and Areas for Improvement
            6. Genre Conventions Used
            
            Story Analysis:
            """
        )
        self.analysis_chain = LLMChain(
            llm=self.openai_model,
            prompt=analysis_prompt,
            output_parser=StrOutputParser()
        )
    
    def generate_story(self, genre: str, theme: str, character: str, setting: str, tone: str = "engaging") -> str:
        """Generate a new story using the OpenAI model"""
        try:
            response = self.story_chain.invoke({
                "genre": genre,
                "theme": theme,
                "character": character,
                "setting": setting,
                "tone": tone
            })
            return response
        except Exception as e:
            return f"Error generating story: {str(e)}"
    
    def enhance_story(self, story: str, enhancement_type: str) -> str:
        """Enhance a story using the Gemini model"""
        try:
            response = self.enhance_chain.invoke({
                "story": story,
                "enhancement_type": enhancement_type
            })
            return response
        except Exception as e:
            return f"Error enhancing story: {str(e)}"
    
    def develop_character(self, character_name: str, character_type: str, story_context: str) -> str:
        """Develop a detailed character profile using OpenAI"""
        try:
            response = self.character_chain.invoke({
                "character_name": character_name,
                "character_type": character_type,
                "story_context": story_context
            })
            return response
        except Exception as e:
            return f"Error developing character: {str(e)}"
    
    def add_plot_twist(self, story_summary: str, twist_type: str) -> str:
        """Add a plot twist using Gemini"""
        try:
            response = self.twist_chain.invoke({
                "story_summary": story_summary,
                "twist_type": twist_type
            })
            return response
        except Exception as e:
            return f"Error adding plot twist: {str(e)}"
    
    def analyze_story(self, story: str) -> str:
        """Analyze a story using OpenAI"""
        try:
            response = self.analysis_chain.invoke({
                "story": story
            })
            return response
        except Exception as e:
            return f"Error analyzing story: {str(e)}"
    
    def create_story_with_enhancements(self, genre: str, theme: str, character: str, setting: str) -> Dict[str, str]:
        """Create a complete story with multiple enhancements"""
        # Generate initial story
        initial_story = self.generate_story(genre, theme, character, setting)
        
        # Enhance with different aspects
        enhanced_descriptions = self.enhance_story(initial_story, "descriptions and imagery")
        enhanced_dialogue = self.enhance_story(enhanced_descriptions, "dialogue and character interactions")
        
        # Add plot twist
        plot_twist = self.add_plot_twist(enhanced_dialogue, "unexpected revelation")
        
        # Analyze the final story
        analysis = self.analyze_story(plot_twist)
        
        return {
            "initial_story": initial_story,
            "enhanced_descriptions": enhanced_descriptions,
            "enhanced_dialogue": enhanced_dialogue,
            "with_plot_twist": plot_twist,
            "analysis": analysis
        }
    
    def save_story_as_pdf(self, story_data: Dict[str, str], filename: str, page_size: str = "A4") -> str:
        """Save a story as a beautifully formatted PDF file"""
        try:
            # Choose page size
            if page_size.upper() == "LETTER":
                pagesize = letter
            else:
                pagesize = A4
            
            # Create PDF document
            pdf_path = f"{filename}.pdf"
            doc = SimpleDocTemplate(pdf_path, pagesize=pagesize)
            
            # Get styles
            styles = getSampleStyleSheet()
            
            # Create custom styles
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                spaceAfter=30,
                alignment=TA_CENTER,
                textColor=HexColor('#2E86AB'),
                spaceBefore=20
            )
            
            subtitle_style = ParagraphStyle(
                'CustomSubtitle',
                parent=styles['Heading2'],
                fontSize=18,
                spaceAfter=20,
                alignment=TA_CENTER,
                textColor=HexColor('#A23B72'),
                spaceBefore=15
            )
            
            section_style = ParagraphStyle(
                'CustomSection',
                parent=styles['Heading3'],
                fontSize=16,
                spaceAfter=15,
                spaceBefore=20,
                textColor=HexColor('#F18F01'),
                leftIndent=20
            )
            
            body_style = ParagraphStyle(
                'CustomBody',
                parent=styles['Normal'],
                fontSize=12,
                spaceAfter=12,
                alignment=TA_JUSTIFY,
                leftIndent=20,
                rightIndent=20,
                leading=18
            )
            
            metadata_style = ParagraphStyle(
                'CustomMetadata',
                parent=styles['Normal'],
                fontSize=11,
                spaceAfter=8,
                alignment=TA_LEFT,
                leftIndent=20,
                textColor=HexColor('#666666')
            )
            
            # Build story content
            story_content = []
            
            # Title
            story_content.append(Paragraph("🌟 AI-Generated Story 🌟", title_style))
            story_content.append(Spacer(1, 20))
            
            # Metadata section
            if "genre" in story_data and "theme" in story_data:
                story_content.append(Paragraph("📚 Story Details", subtitle_style))
                story_content.append(Spacer(1, 10))
                
                if "genre" in story_data:
                    story_content.append(Paragraph(f"<b>Genre:</b> {story_data['genre']}", metadata_style))
                if "theme" in story_data:
                    story_content.append(Paragraph(f"<b>Theme:</b> {story_data['theme']}", metadata_style))
                if "character" in story_data:
                    story_content.append(Paragraph(f"<b>Main Character:</b> {story_data['character']}", metadata_style))
                if "setting" in story_data:
                    story_content.append(Paragraph(f"<b>Setting:</b> {story_data['setting']}", metadata_style))
                if "tone" in story_data:
                    story_content.append(Paragraph(f"<b>Tone:</b> {story_data['tone']}", metadata_style))
                
                story_content.append(Spacer(1, 20))
            
            # Story content
            if "initial_story" in story_data:
                story_content.append(Paragraph("📖 The Story", subtitle_style))
                story_content.append(Spacer(1, 10))
                
                # Split story into paragraphs and add them
                story_text = story_data["initial_story"]
                if isinstance(story_text, dict) and "text" in story_text:
                    story_text = story_text["text"]
                
                paragraphs = story_text.split('\n\n')
                for para in paragraphs:
                    if para.strip():
                        story_content.append(Paragraph(para.strip(), body_style))
                        story_content.append(Spacer(1, 8))
                
                story_content.append(Spacer(1, 20))
            
            # Enhanced versions
            if "enhanced_descriptions" in story_data:
                story_content.append(Paragraph("✨ Enhanced Version", subtitle_style))
                story_content.append(Spacer(1, 10))
                
                enhanced_text = story_data["enhanced_descriptions"]
                if isinstance(enhanced_text, dict) and "text" in enhanced_text:
                    enhanced_text = enhanced_text["text"]
                
                paragraphs = enhanced_text.split('\n\n')
                for para in paragraphs:
                    if para.strip():
                        story_content.append(Paragraph(para.strip(), body_style))
                        story_content.append(Spacer(1, 8))
                
                story_content.append(Spacer(1, 20))
            
            # Plot twist
            if "with_plot_twist" in story_data:
                story_content.append(Paragraph("🔄 With Plot Twist", subtitle_style))
                story_content.append(Spacer(1, 10))
                
                twist_text = story_data["with_plot_twist"]
                if isinstance(twist_text, dict) and "text" in twist_text:
                    twist_text = twist_text["text"]
                
                paragraphs = twist_text.split('\n\n')
                for para in paragraphs:
                    if para.strip():
                        story_content.append(Paragraph(para.strip(), body_style))
                        story_content.append(Spacer(1, 8))
                
                story_content.append(Spacer(1, 20))
            
            # Analysis
            if "analysis" in story_data:
                story_content.append(Paragraph("🔍 Story Analysis", subtitle_style))
                story_content.append(Spacer(1, 10))
                
                analysis_text = story_data["analysis"]
                if isinstance(analysis_text, dict) and "text" in analysis_text:
                    analysis_text = analysis_text["text"]
                
                paragraphs = analysis_text.split('\n\n')
                for para in paragraphs:
                    if para.strip():
                        story_content.append(Paragraph(para.strip(), body_style))
                        story_content.append(Spacer(1, 8))
            
            # Footer
            story_content.append(Spacer(1, 30))
            story_content.append(Paragraph("Generated by AI Story Writer", metadata_style))
            story_content.append(Paragraph(f"Created on: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", metadata_style))
            
            # Build PDF
            doc.build(story_content)
            
            return pdf_path
            
        except Exception as e:
            return f"Error creating PDF: {str(e)}"
    
    def save_simple_story_as_pdf(self, story: str, filename: str, metadata: Dict[str, str] = None, page_size: str = "A4") -> str:
        """Save a simple story as a PDF with optional metadata"""
        try:
            # Choose page size
            if page_size.upper() == "LETTER":
                pagesize = letter
            else:
                pagesize = A4
            
            # Create PDF document
            pdf_path = f"{filename}.pdf"
            doc = SimpleDocTemplate(pdf_path, pagesize=pagesize)
            
            # Get styles
            styles = getSampleStyleSheet()
            
            # Create custom styles
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                spaceAfter=30,
                alignment=TA_CENTER,
                textColor=HexColor('#2E86AB'),
                spaceBefore=20
            )
            
            subtitle_style = ParagraphStyle(
                'CustomSubtitle',
                parent=styles['Heading2'],
                fontSize=18,
                spaceAfter=20,
                alignment=TA_CENTER,
                textColor=HexColor('#A23B72'),
                spaceBefore=15
            )
            
            body_style = ParagraphStyle(
                'CustomBody',
                parent=styles['Normal'],
                fontSize=12,
                spaceAfter=12,
                alignment=TA_JUSTIFY,
                leftIndent=20,
                rightIndent=20,
                leading=18
            )
            
            metadata_style = ParagraphStyle(
                'CustomMetadata',
                parent=styles['Normal'],
                fontSize=11,
                spaceAfter=8,
                alignment=TA_LEFT,
                leftIndent=20,
                textColor=HexColor('#666666')
            )
            
            # Build story content
            story_content = []
            
            # Title
            story_content.append(Paragraph("🌟 AI-Generated Story 🌟", title_style))
            story_content.append(Spacer(1, 20))
            
            # Metadata section
            if metadata:
                story_content.append(Paragraph("📚 Story Details", subtitle_style))
                story_content.append(Spacer(1, 10))
                
                for key, value in metadata.items():
                    if value:
                        story_content.append(Paragraph(f"<b>{key.title()}:</b> {value}", metadata_style))
                
                story_content.append(Spacer(1, 20))
            
            # Story content
            story_content.append(Paragraph("📖 The Story", subtitle_style))
            story_content.append(Spacer(1, 10))
            
            # Split story into paragraphs and add them
            if isinstance(story, dict) and "text" in story:
                story = story["text"]
            
            paragraphs = story.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story_content.append(Paragraph(para.strip(), body_style))
                    story_content.append(Spacer(1, 8))
            
            # Footer
            story_content.append(Spacer(1, 20))
            story_content.append(Paragraph("Generated by Adeesha Waheed", metadata_style))
            story_content.append(Paragraph(f"Created on: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", metadata_style))
            
            # Build PDF
            doc.build(story_content)
            
            return pdf_path
            
        except Exception as e:
            return f"Error creating PDF: {str(e)}"

def main():
    """Main function to demonstrate the StoryWriter capabilities"""
    print("🌟 Welcome to the AI Story Writer! 🌟")
    print("=" * 50)
    
    # Initialize the story writer
    try:
        story_writer = StoryWriter()
        print("✅ Story Writer initialized successfully!")
        print()
    except Exception as e:
        print(f"❌ Error initializing Story Writer: {str(e)}")
        return
    
    # Example usage
    print("📚 Generating a sample story...")
    print()
    
    # Generate a simple story
    story = story_writer.generate_story(
        genre="Fantasy",
        theme="Friendship and courage",
        character="A young dragon who can't fly",
        setting="A magical forest academy",
        tone="whimsical"
    )
    
    print("📖 Generated Story:")
    print("-" * 30)
    print(story)
    print()
    
    # Enhance the story
    print("✨ Enhancing the story with better descriptions...")
    enhanced = story_writer.enhance_story(story, "descriptions and sensory details")
    print("-" * 30)
    print(enhanced)
    print()
    
    # Develop a character
    print("👤 Developing a character profile...")
    character = story_writer.develop_character(
        character_name="Spark",
        character_type="Young dragon",
        story_context="A fantasy story about learning to fly"
    )
    print("-" * 30)
    print(character)
    print()
    
    # Add a plot twist
    print("🔄 Adding a plot twist...")
    twist = story_writer.add_plot_twist(
        story_summary="A young dragon learns to fly with the help of friends",
        twist_type="hidden identity revelation"
    )
    print("-" * 30)
    print(twist)
    print()
    
    # Analyze the story
    print("🔍 Analyzing the story...")
    analysis = story_writer.analyze_story(story)
    print("-" * 30)
    print(analysis)
    print()
    
    print("🎉 Story writing session complete!")
    
    # Demonstrate PDF export
    print("\n📄 Demonstrating PDF export...")
    
    # Save simple story as PDF
    metadata = {
        "genre": "Fantasy",
        "theme": "Friendship and courage",
        "character": "A young dragon who can't fly",
        "setting": "A magical forest academy",
        "tone": "whimsical"
    }
    
    pdf_path = story_writer.save_simple_story_as_pdf(story, "sample_story", metadata)
    if pdf_path.startswith("Error"):
        print(f"❌ {pdf_path}")
    else:
        print(f"✅ Story saved as PDF: {pdf_path}")
    
    print("\nYou can now use the StoryWriter class to create your own stories!")
    print("💡 Use save_story_as_pdf() or save_simple_story_as_pdf() to export as PDF!")

if __name__ == "__main__":
    main()
