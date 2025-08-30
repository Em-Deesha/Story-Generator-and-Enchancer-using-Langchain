#!/usr/bin/env python3
"""
Interactive Story Writer - A command-line interface for creating stories with AI
"""

from Story_Writer import StoryWriter
import sys

def print_banner():
    """Print the application banner"""
    print("🌟" * 20)
    print("    AI STORY WRITER")
    print("🌟" * 20)
    print()

def print_menu():
    """Print the main menu options"""
    print("📚 Choose an option:")
    print("1. 🚀 Generate a new story")
    print("2. ✨ Enhance an existing story")
    print("3. 👤 Develop a character")
    print("4. 🔄 Add a plot twist")
    print("5. 🔍 Analyze a story")
    print("6. 🎭 Create a complete story with enhancements")
    print("7. 📖 Read a sample story")
    print("8. ❌ Exit")
    print()

def get_user_input(prompt: str) -> str:
    """Get user input with error handling"""
    while True:
        try:
            user_input = input(prompt).strip()
            if user_input:
                return user_input
            print("❌ Input cannot be empty. Please try again.")
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            sys.exit(0)

def generate_story_interactive(story_writer: StoryWriter):
    """Interactive story generation"""
    print("\n🚀 Let's create a new story!")
    print("-" * 40)
    
    genre = get_user_input("Enter genre (e.g., Fantasy, Sci-Fi, Mystery): ")
    theme = get_user_input("Enter theme (e.g., Friendship, Courage, Love): ")
    character = get_user_input("Enter main character description: ")
    setting = get_user_input("Enter setting: ")
    tone = get_user_input("Enter tone (e.g., Whimsical, Dark, Inspirational) [default: engaging]: ")
    
    if not tone:
        tone = "engaging"
    
    print("\n⏳ Generating your story... Please wait...")
    
    try:
        story = story_writer.generate_story(genre, theme, character, setting, tone)
        print("\n📖 Your Generated Story:")
        print("=" * 50)
        print(story)
        print("=" * 50)
        
        # Ask if user wants to save
        save = get_user_input("\n💾 Would you like to save this story? (y/n): ").lower()
        if save in ['y', 'yes']:
            filename = get_user_input("Enter filename (without extension): ")
            
            # Save as text file
            with open(f"{filename}.txt", "w", encoding="utf-8") as f:
                f.write(f"Genre: {genre}\n")
                f.write(f"Theme: {theme}\n")
                f.write(f"Character: {character}\n")
                f.write(f"Setting: {setting}\n")
                f.write(f"Tone: {tone}\n")
                f.write("\n" + "="*50 + "\n")
                f.write(story)
            print(f"✅ Story saved to {filename}.txt")
            
            # Ask if user wants PDF as well
            pdf_save = get_user_input("📄 Would you like to save as PDF too? (y/n): ").lower()
            if pdf_save in ['y', 'yes']:
                metadata = {
                    "genre": genre,
                    "theme": theme,
                    "character": character,
                    "setting": setting,
                    "tone": tone
                }
                
                pdf_path = story_writer.save_simple_story_as_pdf(story, filename, metadata)
                if pdf_path.startswith("Error"):
                    print(f"❌ {pdf_path}")
                else:
                    print(f"✅ Story saved as PDF: {pdf_path}")
            
    except Exception as e:
        print(f"❌ Error generating story: {str(e)}")

def enhance_story_interactive(story_writer: StoryWriter):
    """Interactive story enhancement"""
    print("\n✨ Let's enhance your story!")
    print("-" * 40)
    
    print("Enter your story (press Enter twice when done):")
    story_lines = []
    while True:
        line = input()
        if line == "" and story_lines and story_lines[-1] == "":
            break
        story_lines.append(line)
    
    story = "\n".join(story_lines[:-1])  # Remove the last empty line
    
    if not story.strip():
        print("❌ No story provided.")
        return
    
    print("\nEnhancement types:")
    print("1. Descriptions and imagery")
    print("2. Dialogue and character interactions")
    print("3. Plot development")
    print("4. Emotional depth")
    print("5. Pacing and structure")
    
    enhancement_type = get_user_input("Enter enhancement type or describe your own: ")
    
    print("\n⏳ Enhancing your story... Please wait...")
    
    try:
        enhanced = story_writer.enhance_story(story, enhancement_type)
        print("\n✨ Enhanced Story:")
        print("=" * 50)
        print(enhanced)
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error enhancing story: {str(e)}")

def develop_character_interactive(story_writer: StoryWriter):
    """Interactive character development"""
    print("\n👤 Let's develop a character!")
    print("-" * 40)
    
    character_name = get_user_input("Enter character name: ")
    character_type = get_user_input("Enter character type (e.g., Hero, Villain, Sidekick): ")
    story_context = get_user_input("Enter story context: ")
    
    print("\n⏳ Developing your character... Please wait...")
    
    try:
        character_profile = story_writer.develop_character(character_name, character_type, story_context)
        print("\n👤 Character Profile:")
        print("=" * 50)
        print(character_profile)
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error developing character: {str(e)}")

def add_plot_twist_interactive(story_writer: StoryWriter):
    """Interactive plot twist addition"""
    print("\n🔄 Let's add a plot twist!")
    print("-" * 40)
    
    print("Enter your story summary:")
    story_summary = get_user_input("Story summary: ")
    
    print("\nTwist types:")
    print("1. Unexpected revelation")
    print("2. Character betrayal")
    print("3. Hidden identity")
    print("4. Time manipulation")
    print("5. Reality shift")
    
    twist_type = get_user_input("Enter twist type or describe your own: ")
    
    print("\n⏳ Adding plot twist... Please wait...")
    
    try:
        twist = story_writer.add_plot_twist(story_summary, twist_type)
        print("\n🔄 Plot Twist:")
        print("=" * 50)
        print(twist)
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error adding plot twist: {str(e)}")

def analyze_story_interactive(story_writer: StoryWriter):
    """Interactive story analysis"""
    print("\n🔍 Let's analyze your story!")
    print("-" * 40)
    
    print("Enter your story (press Enter twice when done):")
    story_lines = []
    while True:
        line = input()
        if line == "" and story_lines and story_lines[-1] == "":
            break
        story_lines.append(line)
    
    story = "\n".join(story_lines[:-1])
    
    if not story.strip():
        print("❌ No story provided.")
        return
    
    print("\n⏳ Analyzing your story... Please wait...")
    
    try:
        analysis = story_writer.analyze_story(story)
        print("\n🔍 Story Analysis:")
        print("=" * 50)
        print(analysis)
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error analyzing story: {str(e)}")

def create_complete_story_interactive(story_writer: StoryWriter):
    """Interactive complete story creation"""
    print("\n🎭 Let's create a complete story with enhancements!")
    print("-" * 40)
    
    genre = get_user_input("Enter genre: ")
    theme = get_user_input("Enter theme: ")
    character = get_user_input("Enter main character: ")
    setting = get_user_input("Enter setting: ")
    
    print("\n⏳ Creating your complete story... This may take a while...")
    
    try:
        result = story_writer.create_story_with_enhancements(genre, theme, character, setting)
        
        print("\n🎭 Complete Story Creation Results:")
        print("=" * 60)
        
        print("\n📖 Initial Story:")
        print("-" * 30)
        print(result["initial_story"])
        
        print("\n✨ Enhanced with Descriptions:")
        print("-" * 30)
        print(result["enhanced_descriptions"])
        
        print("\n💬 Enhanced with Dialogue:")
        print("-" * 30)
        print(result["enhanced_dialogue"])
        
        print("\n🔄 With Plot Twist:")
        print("-" * 30)
        print(result["with_plot_twist"])
        
        print("\n🔍 Analysis:")
        print("-" * 30)
        print(result["analysis"])
        
        # Save the complete story
        save = get_user_input("\n💾 Would you like to save this complete story? (y/n): ").lower()
        if save in ['y', 'yes']:
            filename = get_user_input("Enter filename (without extension): ")
            
            # Save as text file
            with open(f"{filename}_complete.txt", "w", encoding="utf-8") as f:
                f.write("🎭 COMPLETE STORY WITH ENHANCEMENTS\n")
                f.write("=" * 60 + "\n\n")
                
                f.write("📖 INITIAL STORY:\n")
                f.write("-" * 30 + "\n")
                f.write(result["initial_story"] + "\n\n")
                
                f.write("✨ ENHANCED WITH DESCRIPTIONS:\n")
                f.write("-" * 30 + "\n")
                f.write(result["enhanced_descriptions"] + "\n\n")
                
                f.write("🔄 WITH PLOT TWIST:\n")
                f.write("-" * 30 + "\n")
                f.write(result["with_plot_twist"] + "\n\n")
                
                f.write("🔍 ANALYSIS:\n")
                f.write("-" * 30 + "\n")
                f.write(result["analysis"])
            
            print(f"✅ Complete story saved to {filename}_complete.txt")
            
            # Ask if user wants PDF as well
            pdf_save = get_user_input("📄 Would you like to save as PDF too? (y/n): ").lower()
            if pdf_save in ['y', 'yes']:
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
                
                pdf_path = story_writer.save_story_as_pdf(story_data, f"{filename}_complete")
                if pdf_path.startswith("Error"):
                    print(f"❌ {pdf_path}")
                else:
                    print(f"✅ Complete story saved as PDF: {pdf_path}")
        
    except Exception as e:
        print(f"❌ Error creating complete story: {str(e)}")

def read_sample_story():
    """Display a sample story"""
    sample_story = """
📖 SAMPLE STORY: "The Last Library"

In a world where books had become obsolete, young Maya discovered an ancient library hidden beneath her school. The dusty shelves held stories that could change everything.

As she opened her first book, the words began to glow, and characters stepped out of the pages. Maya realized she had the power to bring stories to life.

But with great power comes great responsibility. The characters wanted to stay in the real world, and Maya had to decide whether to let them roam free or return them to their pages.

In the end, she chose to share the library with others, teaching them that stories are not just words on paper, but living, breathing adventures waiting to be discovered.

The library became a sanctuary for dreamers, and Maya became the guardian of the last place where imagination still thrived.
"""
    print("\n📖 Sample Story:")
    print("=" * 50)
    print(sample_story)
    print("=" * 50)

def main():
    """Main interactive loop"""
    print_banner()
    
    try:
        print("⏳ Initializing Story Writer...")
        story_writer = StoryWriter()
        print("✅ Story Writer initialized successfully!")
        print()
    except Exception as e:
        print(f"❌ Error initializing Story Writer: {str(e)}")
        print("Please check your API keys and try again.")
        return
    
    while True:
        print_menu()
        choice = get_user_input("Enter your choice (1-8): ")
        
        if choice == "1":
            generate_story_interactive(story_writer)
        elif choice == "2":
            enhance_story_interactive(story_writer)
        elif choice == "3":
            develop_character_interactive(story_writer)
        elif choice == "4":
            add_plot_twist_interactive(story_writer)
        elif choice == "5":
            analyze_story_interactive(story_writer)
        elif choice == "6":
            create_complete_story_interactive(story_writer)
        elif choice == "7":
            read_sample_story()
        elif choice == "8":
            print("\n👋 Thank you for using AI Story Writer!")
            print("Happy writing! ✍️")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 8.")
        
        input("\nPress Enter to continue...")
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
