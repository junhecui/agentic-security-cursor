#!/usr/bin/env python3
"""
LangChain Yeelight Agent Examples
This script demonstrates various ways to use the LangChain Yeelight agent.
"""

from langchain_yeelight_agent import SimpleYeelightAgent, YeelightAgent


def basic_agent_example():
    """Example of using the basic Yeelight agent"""
    print("=== Basic Yeelight Agent Example ===")
    
    agent = YeelightAgent()
    
    # Discover bulbs
    print("1. Discovering bulbs...")
    result = agent.discover_bulbs()
    print(result)
    
    # Basic control
    print("\n2. Basic control...")
    response = agent.chat("Turn on the light")
    print(f"Response: {response}")
    
    response = agent.chat("Set brightness to 50%")
    print(f"Response: {response}")
    
    response = agent.chat("Change color to blue")
    print(f"Response: {response}")

def simple_agent_example():
    """Example of using the simplified agent"""
    print("\n=== Simple Yeelight Agent Example ===")
    
    # You need to replace with your actual bulb IP
    bulb_ip = "192.168.8.144"  # Replace with your bulb's IP
    
    try:
        agent = SimpleYeelightAgent(bulb_ip)
        
        print("1. Turning on...")
        result = agent.turn_on()
        print(f"Result: {result}")
        
        print("\n2. Setting brightness...")
        result = agent.set_brightness(75)
        print(f"Result: {result}")
        
        print("\n3. Changing color...")
        result = agent.set_color("red")
        print(f"Result: {result}")
        
        print("\n4. Applying preset...")
        result = agent.apply_preset("warm")
        print(f"Result: {result}")
        
        print("\n5. Turning off...")
        result = agent.turn_off()
        print(f"Result: {result}")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure to update the bulb_ip variable with your actual bulb IP")

def natural_language_examples():
    """Examples of natural language control"""
    print("\n=== Natural Language Control Examples ===")
    
    agent = YeelightAgent()
    
    # Natural language commands
    commands = [
        "Discover all Yeelight bulbs on the network",
        "Turn on the light and set it to warm white",
        "Make the light red and very bright",
        "Apply a relaxing lighting preset",
        "What's the current status of the bulb?",
        "Dim the light to 30% and make it blue",
        "Create a party atmosphere with the lighting",
        "Set the light to focus mode for reading"
    ]
    
    for i, command in enumerate(commands, 1):
        print(f"\n{i}. Command: '{command}'")
        try:
            response = agent.chat(command)
            print(f"   Response: {response}")
        except Exception as e:
            print(f"   Error: {e}")

def conversation_example():
    """Example of maintaining conversation context"""
    print("\n=== Conversation Context Example ===")
    
    agent = YeelightAgent()
    
    # Multi-turn conversation
    conversation = [
        "Hi, I want to control my smart lights",
        "Can you discover any bulbs on the network?",
        "Turn on the first bulb you found",
        "Make it a nice warm color",
        "Actually, make it brighter",
        "What color is it now?",
        "Change it to blue instead",
        "Thanks, you can turn it off now"
    ]
    
    for i, message in enumerate(conversation, 1):
        print(f"\nTurn {i}:")
        print(f"You: {message}")
        try:
            response = agent.chat(message)
            print(f"Agent: {response}")
        except Exception as e:
            print(f"Agent: Error - {e}")

def preset_demo():
    """Demonstrate all available presets"""
    print("\n=== Preset Demonstration ===")
    
    agent = YeelightAgent()
    
    presets = [
        "warm", "cool", "party", "relax", 
        "focus", "night", "sunset", "forest"
    ]
    
    for preset in presets:
        print(f"\nApplying '{preset}' preset...")
        try:
            response = agent.chat(f"Apply {preset} preset")
            print(f"Result: {response}")
        except Exception as e:
            print(f"Error: {e}")

def error_handling_example():
    """Example of error handling"""
    print("\n=== Error Handling Example ===")
    
    agent = YeelightAgent()
    
    # Test various error scenarios
    error_commands = [
        "Turn on a bulb at 999.999.999.999",  # Invalid IP
        "Set brightness to 150%",  # Invalid brightness
        "Apply unknown preset",  # Invalid preset
        "Control a bulb that doesn't exist"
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
    print("LangChain Yeelight Agent Examples")
    print("=" * 50)
    
    try:
        # Run examples
        basic_agent_example()
        print("\n" + "=" * 50)
        
        simple_agent_example()
        print("\n" + "=" * 50)
        
        natural_language_examples()
        print("\n" + "=" * 50)
        
        conversation_example()
        print("\n" + "=" * 50)
        
        preset_demo()
        print("\n" + "=" * 50)
        
        error_handling_example()
        print("\n" + "=" * 50)
        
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
