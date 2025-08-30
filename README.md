# 🌟 AI Story Writer

A powerful AI-powered story writing application built with LangChain, featuring both OpenAI and Google Gemini models for creating, enhancing, and analyzing stories.

## ✨ Features

- **🚀 Story Generation**: Create original stories from scratch using AI
- **✨ Story Enhancement**: Improve existing stories with better descriptions, dialogue, and structure
- **👤 Character Development**: Create detailed character profiles and backstories
- **🔄 Plot Twists**: Add unexpected plot elements to make stories more engaging
- **🔍 Story Analysis**: Get detailed analysis of story structure, themes, and writing techniques
- **🎭 Complete Story Creation**: Generate stories with multiple enhancement layers
- **💾 Save & Export**: Save your stories to text files and PDF files for later use

## 🛠️ Installation

1. **Clone or download the project files**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API keys** in a `.env` file:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## 🚀 Usage

### Option 1: Interactive Mode (Recommended)
Run the interactive story writer for a user-friendly experience:

```bash
python interactive_story_writer.py
```

This will give you a menu-driven interface to:
- Generate new stories
- Enhance existing stories
- Develop characters
- Add plot twists
- Analyze stories
- Create complete enhanced stories

### Option 2: Programmatic Usage
Use the `StoryWriter` class directly in your Python code:

```python
from Story_Writer import StoryWriter

# Initialize the story writer
story_writer = StoryWriter()

# Generate a story
story = story_writer.generate_story(
    genre="Fantasy",
    theme="Friendship and courage",
    character="A young dragon who can't fly",
    setting="A magical forest academy",
    tone="whimsical"
)

# Enhance the story
enhanced = story_writer.enhance_story(story, "descriptions and imagery")

# Develop a character
character = story_writer.develop_character(
    character_name="Spark",
    character_type="Young dragon",
    story_context="A fantasy story about learning to fly"
)

# Add a plot twist
twist = story_writer.add_plot_twist(
    story_summary="A young dragon learns to fly with the help of friends",
    twist_type="hidden identity revelation"
)

# Analyze the story
analysis = story_writer.analyze_story(story)

# Save as PDF
metadata = {
    "genre": "Fantasy",
    "theme": "Friendship and courage",
    "character": "A young dragon who can't fly",
    "setting": "A magical forest academy",
    "tone": "whimsical"
}

# Save simple story as PDF
pdf_path = story_writer.save_simple_story_as_pdf(story, "my_story", metadata)

# Save complete story with enhancements as PDF
complete_story_data = {
    "genre": "Fantasy",
    "theme": "Friendship and courage",
    "character": "A young dragon who can't fly",
    "setting": "A magical forest academy",
    "initial_story": story,
    "enhanced_descriptions": enhanced,
    "with_plot_twist": twist,
    "analysis": analysis
}
pdf_path = story_writer.save_story_as_pdf(complete_story_data, "my_complete_story")
```

## 🔧 Available Models

- **OpenAI GPT-4**: Used for story generation, character development, and story analysis
- **Google Gemini 2.0 Flash**: Used for story enhancement and plot twist generation

## 📚 Story Generation Parameters

When generating stories, you can specify:

- **Genre**: Fantasy, Sci-Fi, Mystery, Romance, Adventure, etc.
- **Theme**: The central message or moral of the story
- **Character**: Description of the main character
- **Setting**: Where and when the story takes place
- **Tone**: The mood or style of the story

## ✨ Enhancement Types

Available enhancement options:

1. **Descriptions and imagery**: Add vivid sensory details
2. **Dialogue and character interactions**: Improve conversations and relationships
3. **Plot development**: Strengthen the story's structure
4. **Emotional depth**: Add emotional layers and character growth
5. **Pacing and structure**: Improve the flow and organization

## 🔄 Plot Twist Types

Common plot twist categories:

1. **Unexpected revelation**: Surprising information that changes everything
2. **Character betrayal**: A trusted character reveals hidden motives
3. **Hidden identity**: Characters are not who they appear to be
4. **Time manipulation**: Changes in timeline or reality
5. **Reality shift**: The world is not what it seems

## 📄 PDF Export Features

The story writer includes powerful PDF export capabilities:

### **save_simple_story_as_pdf()**
- Export individual stories with metadata
- Customizable page sizes (A4, Letter)
- Professional formatting with custom styles
- Color-coded sections and headers

### **save_story_as_pdf()**
- Export complete stories with all enhancements
- Multiple sections: initial story, enhanced versions, plot twists, analysis
- Rich formatting with proper typography
- Automatic timestamp and attribution

## 💾 File Output

Stories can be saved in multiple formats:

### **Text Files (.txt)**
- Story metadata (genre, theme, character, setting, tone)
- The complete story text
- Enhanced versions (if applicable)
- Analysis and insights

### **PDF Files (.pdf)**
- Beautifully formatted with custom styling
- Professional layout with proper typography
- Color-coded sections and headers
- Metadata section with story details
- Multiple page size options (A4, Letter)
- Timestamp and attribution footer

## 🎯 Example Use Cases

- **Creative Writing**: Generate story ideas and expand them
- **Education**: Teach storytelling concepts and techniques
- **Content Creation**: Create engaging content for blogs, social media, or publications
- **Character Development**: Build detailed characters for games, novels, or scripts
- **Story Analysis**: Learn from existing stories and improve writing skills

## 🔍 Troubleshooting

### Common Issues:

1. **API Key Errors**: Ensure your `.env` file contains valid API keys
2. **Model Initialization**: Check that all required packages are installed
3. **Rate Limits**: Be aware of API rate limits for both OpenAI and Google
4. **Memory Issues**: Long stories may require more processing time

### Getting Help:

- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify your API keys are correct and have sufficient credits
- Ensure you're using the virtual environment: `source .venv/bin/activate`

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to contribute by:
- Adding new story generation features
- Improving the prompts and templates
- Adding support for more AI models
- Enhancing the user interface
- Fixing bugs and improving performance

## 🎉 Happy Writing!

Start creating amazing stories with the power of AI! Let your imagination run wild and let the AI help you bring your ideas to life.

---

**Note**: This application uses AI models that may generate content based on their training data. Always review and edit AI-generated content to ensure it meets your standards and requirements.
