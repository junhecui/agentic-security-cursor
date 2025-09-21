#!/usr/bin/env python3
"""
General Purpose LangChain Agent Examples
This script demonstrates various capabilities of the general-purpose agent.
"""

from general_agent import GeneralAgent, ProductivityAgent, SmartHomeAgent


def basic_agent_example():
    """Example of using the basic general agent"""
    print("=== Basic General Agent Example ===")
    
    agent = GeneralAgent()
    
    # Show available tools
    print("Available tools:")
    print(agent.get_available_tools())
    
    # Test various capabilities
    print("\n1. Mathematical calculation:")
    response = agent.chat("Calculate 15 * 23 + 45")
    print(f"Response: {response}")
    
    print("\n2. Time information:")
    response = agent.chat("What time is it?")
    print(f"Response: {response}")
    
    print("\n3. System information:")
    response = agent.chat("Tell me about this system")
    print(f"Response: {response}")

def smart_home_example():
    """Example of using the smart home agent"""
    print("\n=== Smart Home Agent Example ===")
    
    agent = SmartHomeAgent()
    
    print("1. Discovering devices:")
    response = agent.chat("Discover all smart devices on the network")
    print(f"Response: {response}")
    
    print("\n2. Light control:")
    response = agent.chat("Turn on the light and set it to blue")
    print(f"Response: {response}")
    
    print("\n3. Preset application:")
    response = agent.chat("Apply a warm lighting preset")
    print(f"Response: {response}")

def productivity_example():
    """Example of using the productivity agent"""
    print("\n=== Productivity Agent Example ===")
    
    agent = ProductivityAgent()
    
    print("1. Calculation:")
    response = agent.chat("Calculate the area of a circle with radius 5")
    print(f"Response: {response}")
    
    print("\n2. Text analysis:")
    response = agent.chat("Analyze this text: 'The quick brown fox jumps over the lazy dog'")
    print(f"Response: {response}")
    
    print("\n3. File operations:")
    response = agent.chat("Create a file called test.txt with some sample content")
    print(f"Response: {response}")

def web_search_example():
    """Example of web search capabilities"""
    print("\n=== Web Search Example ===")
    
    agent = GeneralAgent()
    
    print("1. Web search:")
    response = agent.chat("Search for the latest news about artificial intelligence")
    print(f"Response: {response}")
    
    print("\n2. Weather information:")
    response = agent.chat("What's the weather like in Tokyo?")
    print(f"Response: {response}")

def file_operations_example():
    """Example of file operations"""
    print("\n=== File Operations Example ===")
    
    agent = GeneralAgent()
    
    print("1. Creating a file:")
    response = agent.chat("Create a file called example.txt with the content 'Hello, World!'")
    print(f"Response: {response}")
    
    print("\n2. Reading a file:")
    response = agent.chat("Read the contents of example.txt")
    print(f"Response: {response}")
    
    print("\n3. Analyzing file content:")
    response = agent.chat("Analyze the text in example.txt")
    print(f"Response: {response}")

def code_execution_example():
    """Example of code execution"""
    print("\n=== Code Execution Example ===")
    
    agent = GeneralAgent()
    
    print("1. Simple calculation:")
    response = agent.chat("Execute this Python code: print(2 + 2)")
    print(f"Response: {response}")
    
    print("\n2. List operations:")
    response = agent.chat("Execute: [x**2 for x in range(5)]")
    print(f"Response: {response}")

def multi_step_task_example():
    """Example of a complex multi-step task"""
    print("\n=== Multi-Step Task Example ===")
    
    agent = GeneralAgent()
    
    print("Complex task: Research and calculate")
    response = agent.chat("""
    I want you to:
    1. Search for the current population of New York City
    2. Calculate what percentage of the US population that represents (US population is about 331 million)
    3. Create a file called nyc_analysis.txt with the results
    """)
    print(f"Response: {response}")

def conversation_example():
    """Example of maintaining conversation context"""
    print("\n=== Conversation Context Example ===")
    
    agent = GeneralAgent()
    
    # Multi-turn conversation
    conversation = [
        "Hello, I need help with some tasks",
        "First, can you calculate 25 * 4?",
        "Now add 100 to that result",
        "What's the square root of that number?",
        "Create a file with that calculation",
        "Thanks for your help!"
    ]
    
    for i, message in enumerate(conversation, 1):
        print(f"\nTurn {i}:")
        print(f"You: {message}")
        try:
            response = agent.chat(message)
            print(f"Agent: {response}")
        except Exception as e:
            print(f"Agent: Error - {e}")

def tool_management_example():
    """Example of tool management"""
    print("\n=== Tool Management Example ===")
    
    agent = GeneralAgent()
    
    print("1. Show available tools:")
    tools_info = agent.get_available_tools()
    print(tools_info)
    
    print("\n2. Disable Yeelight category:")
    success = agent.disable_category("yeelight")
    print(f"Disabled Yeelight category: {success}")
    
    print("\n3. Show tools after disabling:")
    tools_info = agent.get_available_tools()
    print(tools_info)
    
    print("\n4. Re-enable Yeelight category:")
    success = agent.enable_category("yeelight")
    print(f"Re-enabled Yeelight category: {success}")

def error_handling_example():
    """Example of error handling"""
    print("\n=== Error Handling Example ===")
    
    agent = GeneralAgent()
    
    # Test various error scenarios
    error_commands = [
        "Calculate 1 / 0",  # Division by zero
        "Read a file that doesn't exist",  # File not found
        "Search for something with invalid parameters",  # Invalid search
        "Execute dangerous code"  # Potentially dangerous code
    ]
    
    for command in error_commands:
        print(f"\nTesting: '{command}'")
        try:
            response = agent.chat(command)
            print(f"Response: {response}")
        except Exception as e:
            print(f"Error handled: {e}")

def main():
    """Run all examples"""
    print("General Purpose LangChain Agent Examples")
    print("=" * 60)
    
    try:
        # Run examples
        basic_agent_example()
        print("\n" + "=" * 60)
        
        smart_home_example()
        print("\n" + "=" * 60)
        
        productivity_example()
        print("\n" + "=" * 60)
        
        web_search_example()
        print("\n" + "=" * 60)
        
        file_operations_example()
        print("\n" + "=" * 60)
        
        code_execution_example()
        print("\n" + "=" * 60)
        
        multi_step_task_example()
        print("\n" + "=" * 60)
        
        conversation_example()
        print("\n" + "=" * 60)
        
        tool_management_example()
        print("\n" + "=" * 60)
        
        error_handling_example()
        print("\n" + "=" * 60)
        
        print("\nAll examples completed!")
        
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
