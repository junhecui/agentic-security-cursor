#!/usr/bin/env python3
"""
Main entry point for the General Purpose LangChain Agent
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents.main_agent import GeneralAgent, SmartHomeAgent, ProductivityAgent

def main():
    """Main entry point"""
    print("=== General Purpose LangChain Agent ===\n")
    
    try:
        # Create agent
        agent = GeneralAgent()
        
        print("Agent created successfully!")
        print("Available capabilities:")
        print(agent.get_available_tools())
        
        print("\nYou can now ask me to help with various tasks:")
        print("- 'Control my smart lights'")
        print("- 'Search the web for Python tutorials'")
        print("- 'Calculate 15 * 23 + 45'")
        print("- 'What's the weather in New York?'")
        print("- 'Read the file example.txt'")
        print("- 'Analyze this text: Hello world'")
        print("- 'What time is it?'")
        print("\nType 'quit' to exit.\n")
        
        while True:
            user_input = input("You: ")
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Agent: Goodbye!")
                break
            
            response = agent.chat(user_input)
            print(f"Agent: {response}\n")
    
    except ValueError as e:
        print(f"Error: {e}")
        print("\nTo fix this:")
        print("1. Get an OpenAI API key from https://platform.openai.com/api-keys")
        print("2. Set it as an environment variable: export OPENAI_API_KEY='your-key-here'")
        print("3. Or create a .env file with: OPENAI_API_KEY=your-key-here")
    
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
