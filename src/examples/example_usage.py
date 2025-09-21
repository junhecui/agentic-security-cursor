#!/usr/bin/env python3
"""
Example usage of the Simple OpenAI Agent
This script demonstrates different ways to use the agent.
"""

from agent import CodeAgent, SimpleAgent, TaskAgent, WritingAgent


def basic_agent_example():
    """Example of using the basic agent"""
    print("=== Basic Agent Example ===")
    
    agent = SimpleAgent()
    agent.add_system_message("You are a helpful assistant that explains things clearly.")
    
    # Single question
    response = agent.chat("What is machine learning?")
    print(f"Agent: {response}\n")
    
    # Follow-up question (maintains context)
    response = agent.chat("Can you give me a simple example?")
    print(f"Agent: {response}\n")

def code_agent_example():
    """Example of using the code agent"""
    print("=== Code Agent Example ===")
    
    code_agent = CodeAgent()
    
    # Generate code
    response = code_agent.generate_code(
        "A function that calculates the factorial of a number",
        "python"
    )
    print("Generated code:")
    print(response)
    print()
    
    # Review code
    sample_code = """
def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
"""
    
    response = code_agent.review_code(sample_code, "python")
    print("Code review:")
    print(response)
    print()

def writing_agent_example():
    """Example of using the writing agent"""
    print("=== Writing Agent Example ===")
    
    writing_agent = WritingAgent()
    
    # Write content
    response = writing_agent.write_content(
        "The benefits of renewable energy",
        "article",
        "short"
    )
    print("Generated article:")
    print(response)
    print()
    
    # Edit text
    text_to_edit = "The weather is nice today. I like it."
    response = writing_agent.edit_text(text_to_edit, "Make this more formal and detailed")
    print("Edited text:")
    print(response)
    print()

def task_agent_example():
    """Example of using a custom task agent"""
    print("=== Custom Task Agent Example ===")
    
    # Create a math tutor agent
    math_agent = TaskAgent("helping students learn mathematics and solve math problems")
    
    response = math_agent.execute_task("Explain how to solve quadratic equations")
    print("Math tutor response:")
    print(response)
    print()

def conversation_example():
    """Example of maintaining conversation context"""
    print("=== Conversation Context Example ===")
    
    agent = SimpleAgent()
    agent.add_system_message("You are a travel assistant. Be helpful and enthusiastic about travel.")
    
    # Multi-turn conversation
    print("Agent: Hi! I'm your travel assistant. Where would you like to go?")
    
    # Simulate a conversation
    messages = [
        "I want to visit Japan",
        "What's the best time to go?",
        "What should I pack?",
        "Any recommendations for Tokyo?"
    ]
    
    for msg in messages:
        print(f"\nYou: {msg}")
        response = agent.chat(msg)
        print(f"Agent: {response}")
    
    print(f"\nConversation history length: {len(agent.get_history())} messages")

def streaming_example():
    """Example of streaming responses"""
    print("=== Streaming Response Example ===")
    
    agent = SimpleAgent()
    agent.add_system_message("You are a storyteller. Tell engaging stories.")
    
    print("Agent (streaming): ", end="")
    response = agent.chat("Tell me a short story about a robot learning to paint", stream=True)
    print()

def main():
    """Run all examples"""
    print("OpenAI Agent Examples\n")
    print("=" * 50)
    
    try:
        # Run examples
        basic_agent_example()
        print("=" * 50)
        
        code_agent_example()
        print("=" * 50)
        
        writing_agent_example()
        print("=" * 50)
        
        task_agent_example()
        print("=" * 50)
        
        conversation_example()
        print("=" * 50)
        
        streaming_example()
        print("=" * 50)
        
        print("\nAll examples completed successfully!")
        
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
