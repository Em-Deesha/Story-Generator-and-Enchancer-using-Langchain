import streamlit as st
import os
import time
from datetime import datetime
import base64
from Story_Writer import StoryWriter
import tempfile

# Page configuration
st.set_page_config(
    page_title="🌟 AI Story Writer",
    page_icon="🌟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    
    .story-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border-left: 5px solid #667eea;
    }
    
    .enhancement-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    .character-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    .twist-card {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    .analysis-card {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        text-align: center;
        margin: 0.5rem;
    }
    
    .download-btn {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        padding: 0.5rem 1rem;
        border: none;
        border-radius: 25px;
        cursor: pointer;
        text-decoration: none;
        display: inline-block;
        margin: 0.5rem;
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
    }
    
    .stButton > button:hover {
        background: linear-gradient(45deg, #764ba2, #667eea);
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f093fb 0%, #f5576c 100%);
    }
    
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
    
    .stTextArea > div > div > textarea {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
    
    .stSelectbox > div > div > select {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'story_writer' not in st.session_state:
    st.session_state.story_writer = None
if 'current_story' not in st.session_state:
    st.session_state.current_story = None
if 'story_history' not in st.session_state:
    st.session_state.story_history = []

def initialize_story_writer():
    """Initialize the StoryWriter with loading animation"""
    if st.session_state.story_writer is None:
        with st.spinner("🚀 Initializing AI Story Writer..."):
            try:
                st.session_state.story_writer = StoryWriter()
                st.success("✅ AI Story Writer initialized successfully!")
                return True
            except Exception as e:
                st.error(f"❌ Error initializing Story Writer: {str(e)}")
                return False
    return True

def main_header():
    """Display the main header"""
    st.markdown("""
    <div class="main-header">
        <h1>🌟 AI Story Writer 🌟</h1>
        <p style="font-size: 1.2rem; margin: 0;">Create, enhance, and analyze stories with the power of AI</p>
        <p style="font-size: 1rem; margin: 0; opacity: 0.9;">Powered by OpenAI GPT-4 & Google Gemini</p>
    </div>
    """, unsafe_allow_html=True)

def sidebar_navigation():
    """Create the sidebar navigation"""
    st.sidebar.markdown("## 🧭 Navigation")
    
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["🏠 Home", "🚀 Story Generator", "✨ Story Enhancer", "👤 Character Developer", 
         "🔄 Plot Twist Creator", "🔍 Story Analyzer", "🎭 Complete Story Creator", "📚 Story Library"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("## 📊 Quick Stats")
    
    # Display metrics
    col1, col2 = st.sidebar.columns(2)
    with col1:
        st.metric("Stories Created", len(st.session_state.story_history))
    with col2:
        st.metric("Characters Developed", len([s for s in st.session_state.story_history if 'character' in s]))
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("## ⚙️ Settings")
    
    # Page size selection for PDF export
    page_size = st.sidebar.selectbox(
        "PDF Page Size:",
        ["A4", "Letter"],
        help="Choose the page size for PDF exports"
    )
    
    return page, page_size

def home_page():
    """Display the home page"""
    st.markdown("## 🏠 Welcome to AI Story Writer!")
    
    col1, col2 = st.sidebar.columns(2)
    
    # Feature overview
    st.markdown("""
    ### ✨ What You Can Do:
    
    **🚀 Story Generation**
    - Create original stories from scratch
    - Choose genre, theme, character, and setting
    - AI-powered creative writing
    
    **✨ Story Enhancement**
    - Improve existing stories
    - Add better descriptions and dialogue
    - Enhance emotional depth and pacing
    
    **👤 Character Development**
    - Create detailed character profiles
    - Develop backstories and motivations
    - Build character arcs
    
    **🔄 Plot Twists**
    - Add unexpected plot elements
    - Create surprising revelations
    - Maintain story coherence
    
    **🔍 Story Analysis**
    - Analyze story structure and themes
    - Get writing improvement suggestions
    - Understand genre conventions
    
    **📄 Export Options**
    - Save as text files
    - Export as beautiful PDFs
    - Professional formatting
    """)
    
    # Quick start guide
    st.markdown("### 🚀 Quick Start:")
    st.markdown("1. Go to **Story Generator** to create your first story")
    st.markdown("2. Use **Story Enhancer** to improve your writing")
    st.markdown("3. Develop characters with **Character Developer**")
    st.markdown("4. Export your stories as PDFs for sharing")
    
    # Sample story showcase
    if st.session_state.story_history:
        st.markdown("### 📚 Recent Stories:")
        for i, story in enumerate(st.session_state.story_history[-3:], 1):
            with st.expander(f"Story {i}: {story.get('title', 'Untitled')}"):
                st.write(story.get('story', '')[:200] + "...")

def story_generator_page():
    """Display the story generator page"""
    st.markdown("## 🚀 Story Generator")
    st.markdown("Create original stories with AI assistance!")
    
    # Story parameters
    col1, col2 = st.columns(2)
    
    with col1:
        genre = st.selectbox(
            "Genre:",
            ["Fantasy", "Science Fiction", "Mystery", "Romance", "Adventure", 
             "Horror", "Historical Fiction", "Contemporary", "Dystopian", "Magical Realism"]
        )
        
        theme = st.text_input(
            "Theme:",
            placeholder="e.g., Friendship and courage, Love conquers all, Good vs evil"
        )
        
        character = st.text_input(
            "Main Character:",
            placeholder="e.g., A young dragon who can't fly, A detective with a secret"
        )
    
    with col2:
        setting = st.text_input(
            "Setting:",
            placeholder="e.g., A magical forest academy, A futuristic city in 2050"
        )
        
        tone = st.selectbox(
            "Tone:",
            ["Whimsical", "Dark", "Inspirational", "Humorous", "Serious", 
             "Mysterious", "Romantic", "Adventurous", "Thoughtful", "Engaging"]
        )
        
        story_length = st.selectbox(
            "Story Length:",
            ["Short (300-500 words)", "Medium (500-800 words)", "Long (800-1200 words)"]
        )
    
    # Generate button
    if st.button("🚀 Generate Story", type="primary"):
        if not initialize_story_writer():
            return
        
        if not all([genre, theme, character, setting]):
            st.warning("⚠️ Please fill in all required fields!")
            return
        
        with st.spinner("🎭 AI is crafting your story..."):
            try:
                story = st.session_state.story_writer.generate_story(
                    genre=genre,
                    theme=theme,
                    character=character,
                    setting=setting,
                    tone=tone
                )
                
                # Store in session state
                story_data = {
                    'title': f"{genre} Story: {character}",
                    'genre': genre,
                    'theme': theme,
                    'character': character,
                    'setting': setting,
                    'tone': tone,
                    'story': story,
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                st.session_state.current_story = story_data
                st.session_state.story_history.append(story_data)
                
                # Display the story
                st.markdown("### 📖 Your Generated Story:")
                st.markdown(f"""
                <div class="story-card">
                    <h4>📚 Story Details:</h4>
                    <p><strong>Genre:</strong> {genre}</p>
                    <p><strong>Theme:</strong> {theme}</p>
                    <p><strong>Character:</strong> {character}</p>
                    <p><strong>Setting:</strong> {setting}</p>
                    <p><strong>Tone:</strong> {tone}</p>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("### 📝 Story Content:")
                st.write(story)
                
                # Export options
                st.markdown("### 💾 Export Options:")
                col1, col2 = st.columns(2)
                
                with col1:
                    if st.button("📄 Save as Text"):
                        # Create text file
                        text_content = f"""AI-Generated Story
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Genre: {genre}
Theme: {theme}
Character: {character}
Setting: {setting}
Tone: {tone}

{story}"""
                        
                        st.download_button(
                            label="📥 Download Text File",
                            data=text_content,
                            file_name=f"{genre.lower()}_story_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain"
                        )
                
                with col2:
                    if st.button("📄 Save as PDF"):
                        # Create PDF
                        metadata = {
                            "genre": genre,
                            "theme": theme,
                            "character": character,
                            "setting": setting,
                            "tone": tone
                        }
                        
                        pdf_path = st.session_state.story_writer.save_simple_story_as_pdf(
                            story, f"temp_story_{datetime.now().strftime('%Y%m%d_%H%M%S')}", metadata
                        )
                        
                        if not pdf_path.startswith("Error"):
                            with open(pdf_path, "rb") as f:
                                st.download_button(
                                    label="📥 Download PDF",
                                    data=f.read(),
                                    file_name=f"{genre.lower()}_story_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                                    mime="application/pdf"
                                )
                        else:
                            st.error(f"❌ {pdf_path}")
                
            except Exception as e:
                st.error(f"❌ Error generating story: {str(e)}")

def story_enhancer_page():
    """Display the story enhancer page"""
    st.markdown("## ✨ Story Enhancer")
    st.markdown("Improve your existing stories with AI enhancement!")
    
    # Input story
    story_input = st.text_area(
        "Enter your story to enhance:",
        height=200,
        placeholder="Paste your story here..."
    )
    
    # Enhancement options
    enhancement_type = st.selectbox(
        "Enhancement Type:",
        ["Descriptions and imagery", "Dialogue and character interactions", 
         "Plot development", "Emotional depth", "Pacing and structure"]
    )
    
    if st.button("✨ Enhance Story", type="primary"):
        if not story_input.strip():
            st.warning("⚠️ Please enter a story to enhance!")
            return
        
        if not initialize_story_writer():
            return
        
        with st.spinner("✨ AI is enhancing your story..."):
            try:
                enhanced = st.session_state.story_writer.enhance_story(
                    story_input, enhancement_type
                )
                
                # Display results
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### 📝 Original Story:")
                    st.markdown(f"""
                    <div class="story-card">
                        {story_input}
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown("### ✨ Enhanced Story:")
                    st.markdown(f"""
                    <div class="enhancement-card">
                        {enhanced}
                    </div>
                    """, unsafe_allow_html=True)
                
                # Export enhanced story
                st.markdown("### 💾 Download Enhanced Story:")
                if st.button("📥 Download Enhanced Story"):
                    enhanced_content = f"""Enhanced Story
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Original Story:
{story_input}

Enhancement Type: {enhancement_type}

Enhanced Story:
{enhanced}"""
                    
                    st.download_button(
                        label="📥 Download Text File",
                        data=enhanced_content,
                        file_name=f"enhanced_story_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
                
            except Exception as e:
                st.error(f"❌ Error enhancing story: {str(e)}")

def character_developer_page():
    """Display the character developer page"""
    st.markdown("## 👤 Character Developer")
    st.markdown("Create detailed character profiles with AI assistance!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        character_name = st.text_input("Character Name:", placeholder="e.g., Spark, Luna, Max")
        character_type = st.selectbox(
            "Character Type:",
            ["Hero", "Villain", "Sidekick", "Mentor", "Love Interest", "Comic Relief", "Antagonist"]
        )
    
    with col2:
        story_context = st.text_area(
            "Story Context:",
            placeholder="Describe the story or world this character lives in...",
            height=100
        )
    
    if st.button("👤 Develop Character", type="primary"):
        if not all([character_name, character_type, story_context]):
            st.warning("⚠️ Please fill in all fields!")
            return
        
        if not initialize_story_writer():
            return
        
        with st.spinner("👤 AI is developing your character..."):
            try:
                character_profile = st.session_state.story_writer.develop_character(
                    character_name, character_type, story_context
                )
                
                st.markdown("### 👤 Character Profile:")
                st.markdown(f"""
                <div class="character-card">
                    <h4>🎭 {character_name} - {character_type}</h4>
                    {character_profile}
                </div>
                """, unsafe_allow_html=True)
                
                # Export character profile
                st.markdown("### 💾 Download Character Profile:")
                if st.button("📥 Download Character Profile"):
                    profile_content = f"""Character Profile
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Name: {character_name}
Type: {character_type}
Context: {story_context}

{character_profile}"""
                    
                    st.download_button(
                        label="📥 Download Text File",
                        data=profile_content,
                        file_name=f"character_{character_name.lower()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
                
            except Exception as e:
                st.error(f"❌ Error developing character: {str(e)}")

def plot_twist_page():
    """Display the plot twist creator page"""
    st.markdown("## 🔄 Plot Twist Creator")
    st.markdown("Add unexpected plot elements to make your story more engaging!")
    
    story_summary = st.text_area(
        "Story Summary:",
        placeholder="Briefly describe your story and where you want to add the twist...",
        height=150
    )
    
    twist_type = st.selectbox(
        "Twist Type:",
        ["Unexpected revelation", "Character betrayal", "Hidden identity", 
         "Time manipulation", "Reality shift", "Custom"]
    )
    
    if twist_type == "Custom":
        custom_twist = st.text_input("Describe your custom twist type:")
        twist_type = custom_twist if custom_twist else "Unexpected revelation"
    
    if st.button("🔄 Add Plot Twist", type="primary"):
        if not story_summary.strip():
            st.warning("⚠️ Please enter a story summary!")
            return
        
        if not initialize_story_writer():
            return
        
        with st.spinner("🔄 AI is creating your plot twist..."):
            try:
                twist = st.session_state.story_writer.add_plot_twist(
                    story_summary, twist_type
                )
                
                st.markdown("### 🔄 Your Plot Twist:")
                st.markdown(f"""
                <div class="twist-card">
                    <h4>🎭 Twist Type: {twist_type}</h4>
                    {twist}
                </div>
                """, unsafe_allow_html=True)
                
                # Export plot twist
                st.markdown("### 💾 Download Plot Twist:")
                if st.button("📥 Download Plot Twist"):
                    twist_content = f"""Plot Twist
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Story Summary:
{story_summary}

Twist Type: {twist_type}

Plot Twist:
{twist}"""
                    
                    st.download_button(
                        label="📥 Download Text File",
                        data=twist_content,
                        file_name=f"plot_twist_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
                
            except Exception as e:
                st.error(f"❌ Error creating plot twist: {str(e)}")

def story_analyzer_page():
    """Display the story analyzer page"""
    st.markdown("## 🔍 Story Analyzer")
    st.markdown("Get detailed analysis of your story's structure, themes, and writing techniques!")
    
    story_to_analyze = st.text_area(
        "Enter your story for analysis:",
        height=300,
        placeholder="Paste your story here for comprehensive analysis..."
    )
    
    if st.button("🔍 Analyze Story", type="primary"):
        if not story_to_analyze.strip():
            st.warning("⚠️ Please enter a story to analyze!")
            return
        
        if not initialize_story_writer():
            return
        
        with st.spinner("🔍 AI is analyzing your story..."):
            try:
                analysis = st.session_state.story_writer.analyze_story(story_to_analyze)
                
                st.markdown("### 🔍 Story Analysis:")
                st.markdown(f"""
                <div class="analysis-card">
                    {analysis}
                </div>
                """, unsafe_allow_html=True)
                
                # Export analysis
                st.markdown("### 💾 Download Analysis:")
                if st.button("📥 Download Analysis"):
                    analysis_content = f"""Story Analysis
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Story:
{story_to_analyze}

Analysis:
{analysis}"""
                    
                    st.download_button(
                        label="📥 Download Text File",
                        data=analysis_content,
                        file_name=f"story_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
                
            except Exception as e:
                st.error(f"❌ Error analyzing story: {str(e)}")

def complete_story_creator_page():
    """Display the complete story creator page"""
    st.markdown("## 🎭 Complete Story Creator")
    st.markdown("Create a complete story with multiple enhancement layers!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        genre = st.text_input("Genre:", placeholder="e.g., Fantasy, Sci-Fi, Mystery")
        theme = st.text_input("Theme:", placeholder="e.g., Friendship, Courage, Love")
    
    with col2:
        character = st.text_input("Main Character:", placeholder="e.g., A young wizard, A space explorer")
        setting = st.text_input("Setting:", placeholder="e.g., A magical school, A distant planet")
    
    if st.button("🎭 Create Complete Story", type="primary"):
        if not all([genre, theme, character, setting]):
            st.warning("⚠️ Please fill in all fields!")
            return
        
        if not initialize_story_writer():
            return
        
        with st.spinner("🎭 AI is creating your complete story... This may take a while..."):
            try:
                result = st.session_state.story_writer.create_story_with_enhancements(
                    genre, theme, character, setting
                )
                
                # Display results in tabs
                tab1, tab2, tab3, tab4, tab5 = st.tabs([
                    "📖 Initial Story", "✨ Enhanced", "🔄 With Twist", "🔍 Analysis", "💾 Export"
                ])
                
                with tab1:
                    st.markdown("### 📖 Initial Story:")
                    st.write(result["initial_story"])
                
                with tab2:
                    st.markdown("### ✨ Enhanced Version:")
                    st.write(result["enhanced_descriptions"])
                
                with tab3:
                    st.markdown("### 🔄 With Plot Twist:")
                    st.write(result["with_plot_twist"])
                
                with tab4:
                    st.markdown("### 🔍 Story Analysis:")
                    st.write(result["analysis"])
                
                with tab5:
                    st.markdown("### 💾 Export Options:")
                    
                    # Prepare data for PDF export
                    story_data = {
                        "genre": genre,
                        "theme": theme,
                        "character": character,
                        "setting": setting,
                        "initial_story": result["initial_story"],
                        "enhanced_descriptions": result["enhanced_descriptions"],
                        "with_plot_twist": result["with_plot_twist"],
                        "analysis": result["analysis"]
                    }
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # Text export
                        complete_text = f"""🎭 COMPLETE STORY WITH ENHANCEMENTS
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Genre: {genre}
Theme: {theme}
Character: {character}
Setting: {setting}

📖 INITIAL STORY:
{result["initial_story"]}

✨ ENHANCED VERSION:
{result["enhanced_descriptions"]}

🔄 WITH PLOT TWIST:
{result["with_plot_twist"]}

🔍 ANALYSIS:
{result["analysis"]}"""
                        
                        st.download_button(
                            label="📥 Download Complete Text",
                            data=complete_text,
                            file_name=f"complete_story_{genre.lower()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain"
                        )
                    
                    with col2:
                        # PDF export
                        if st.button("📄 Create PDF"):
                            pdf_path = st.session_state.story_writer.save_story_as_pdf(
                                story_data, f"complete_story_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                            )
                            
                            if not pdf_path.startswith("Error"):
                                with open(pdf_path, "rb") as f:
                                    st.download_button(
                                        label="📥 Download PDF",
                                        data=f.read(),
                                        file_name=f"complete_story_{genre.lower()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                                        mime="application/pdf"
                                    )
                            else:
                                st.error(f"❌ {pdf_path}")
                
            except Exception as e:
                st.error(f"❌ Error creating complete story: {str(e)}")

def story_library_page():
    """Display the story library page"""
    st.markdown("## 📚 Story Library")
    st.markdown("Browse and manage your created stories!")
    
    if not st.session_state.story_history:
        st.info("📚 No stories created yet. Start by generating your first story!")
        return
    
    # Search and filter
    col1, col2 = st.columns(2)
    
    with col1:
        search_term = st.text_input("🔍 Search stories:", placeholder="Search by title, genre, or content...")
    
    with col2:
        genre_filter = st.selectbox(
            "🎭 Filter by genre:",
            ["All Genres"] + list(set([s.get('genre', 'Unknown') for s in st.session_state.story_history]))
    
    # Filter stories
    filtered_stories = st.session_state.story_history
    
    if search_term:
        filtered_stories = [s for s in filtered_stories if 
                          search_term.lower() in s.get('title', '').lower() or
                          search_term.lower() in s.get('story', '').lower()]
    
    if genre_filter != "All Genres":
        filtered_stories = [s for s in filtered_stories if s.get('genre') == genre_filter]
    
    # Display stories
    for i, story in enumerate(filtered_stories):
        with st.expander(f"📖 {story.get('title', 'Untitled')} - {story.get('timestamp', 'Unknown')}"):
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"**Genre:** {story.get('genre', 'Unknown')}")
                st.markdown(f"**Theme:** {story.get('theme', 'Unknown')}")
                st.markdown(f"**Character:** {story.get('character', 'Unknown')}")
                st.markdown(f"**Setting:** {story.get('setting', 'Unknown')}")
                st.markdown(f"**Tone:** {story.get('tone', 'Unknown')}")
                
                st.markdown("**Story Preview:**")
                story_text = story.get('story', '')
                if isinstance(story_text, dict) and 'text' in story_text:
                    story_text = story_text['text']
                st.write(story_text[:300] + "..." if len(str(story_text)) > 300 else story_text)
            
            with col2:
                if st.button(f"📥 Download {i}", key=f"download_{i}"):
                    # Create text file
                    text_content = f"""AI-Generated Story
{story.get('timestamp', 'Unknown')}

Genre: {story.get('genre', 'Unknown')}
Theme: {story.get('theme', 'Unknown')}
Character: {story.get('character', 'Unknown')}
Setting: {story.get('setting', 'Unknown')}
Tone: {story.get('tone', 'Unknown')}

{story_text}"""
                    
                    st.download_button(
                        label="📥 Download Text",
                        data=text_content,
                        file_name=f"{story.get('genre', 'story').lower()}_{i}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )

def main():
    """Main application function"""
    # Initialize
    if not initialize_story_writer():
        st.error("❌ Failed to initialize AI Story Writer. Please check your API keys.")
        return
    
    # Display header
    main_header()
    
    # Sidebar navigation
    page, page_size = sidebar_navigation()
    
    # Page routing
    if page == "🏠 Home":
        home_page()
    elif page == "🚀 Story Generator":
        story_generator_page()
    elif page == "✨ Story Enhancer":
        story_enhancer_page()
    elif page == "👤 Character Developer":
        character_developer_page()
    elif page == "🔄 Plot Twist Creator":
        plot_twist_page()
    elif page == "🔍 Story Analyzer":
        story_analyzer_page()
    elif page == "🎭 Complete Story Creator":
        complete_story_creator_page()
    elif page == "📚 Story Library":
        story_library_page()

if __name__ == "__main__":
    main()
