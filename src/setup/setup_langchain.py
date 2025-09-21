#!/usr/bin/env python3
"""
Setup script for LangChain Yeelight Agent
This script helps you set up the LangChain agent with Yeelight integration.
"""

import os
import subprocess
import sys


def check_api_key():
    """Check if OpenAI API key is set"""
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        print("✓ OpenAI API key found in environment variables")
        return True
    else:
        print("✗ OpenAI API key not found in environment variables")
        return False

def install_requirements():
    """Install required packages"""
    print("Installing LangChain requirements...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "src/requirements.txt"
        ], check=True, capture_output=True, text=True)
        print("✓ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install requirements: {e}")
        print(f"  Error output: {e.stderr}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error installing requirements: {e}")
        return False

def test_langchain_imports():
    """Test if LangChain modules can be imported"""
    print("Testing LangChain imports...")
    try:
        from langchain.agents import AgentExecutor, create_openai_tools_agent
        from langchain.memory import ConversationBufferMemory
        from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
        from langchain.tools import Tool
        from langchain_openai import ChatOpenAI
        print("✓ LangChain imports successful")
        return True
    except ImportError as e:
        print(f"✗ LangChain import failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error importing LangChain: {e}")
        return False

def test_yeelight_tools():
    """Test if Yeelight tools can be imported"""
    print("Testing Yeelight tools...")
    try:
        from yeelight_tools import get_yeelight_tools
        tools = get_yeelight_tools()
        print(f"✓ Yeelight tools imported successfully ({len(tools)} tools)")
        return True
    except ImportError as e:
        print(f"✗ Yeelight tools import failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error importing Yeelight tools: {e}")
        return False

def test_agent_creation():
    """Test if the agent can be created"""
    print("Testing agent creation...")
    try:
        from langchain_yeelight_agent import YeelightAgent
        agent = YeelightAgent()
        print("✓ Yeelight agent created successfully")
        return True
    except ValueError as e:
        print(f"✗ Agent creation failed (API key issue): {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error creating agent: {e}")
        return False

def test_basic_functionality():
    """Test basic agent functionality"""
    print("Testing basic functionality...")
    try:
        from langchain_yeelight_agent import YeelightAgent
        agent = YeelightAgent()
        
        # Test a simple command that doesn't require a bulb
        response = agent.chat("Hello, can you help me control my Yeelight bulbs?")
        print(f"✓ Agent responded: {response[:100]}...")
        return True
    except Exception as e:
        print(f"✗ Basic functionality test failed: {e}")
        return False

def create_env_file():
    """Create a .env file for the API key"""
    env_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Specify model (defaults to gpt-4)
OPENAI_MODEL=gpt-4

# Optional: Set temperature (0.0 to 2.0, defaults to 0.7)
OPENAI_TEMPERATURE=0.7

# Optional: Default Yeelight bulb IP
YEELIGHT_BULB_IP=192.168.8.144
"""
    
    env_file = ".env"
    if os.path.exists(env_file):
        print(f"✓ {env_file} already exists")
        return True
    
    try:
        with open(env_file, 'w') as f:
            f.write(env_content)
        print(f"✓ Created {env_file} file")
        print(f"  Please edit {env_file} and add your OpenAI API key")
        return True
    except Exception as e:
        print(f"✗ Failed to create {env_file}: {e}")
        return False

def main():
    """Main setup function"""
    print("=== LangChain Yeelight Agent Setup ===\n")
    
    # Check if we're in the right directory
    if not os.path.exists("src/langchain_yeelight_agent.py"):
        print("✗ Please run this script from the project root directory")
        print("  (The directory containing the 'src' folder)")
        return False
    
    print("1. Checking API key...")
    api_key_ok = check_api_key()
    
    if not api_key_ok:
        print("\n2. Creating .env file...")
        create_env_file()
        print("\n   Please:")
        print("   1. Get an API key from https://platform.openai.com/api-keys")
        print("   2. Edit the .env file and add your API key")
        print("   3. Run this setup script again")
        return False
    
    print("\n2. Installing requirements...")
    if not install_requirements():
        return False
    
    print("\n3. Testing LangChain imports...")
    if not test_langchain_imports():
        return False
    
    print("\n4. Testing Yeelight tools...")
    if not test_yeelight_tools():
        return False
    
    print("\n5. Testing agent creation...")
    if not test_agent_creation():
        return False
    
    print("\n6. Testing basic functionality...")
    if not test_basic_functionality():
        return False
    
    print("\n✓ Setup completed successfully!")
    print("\nYou can now use the LangChain Yeelight agent:")
    print("  python src/langchain_yeelight_agent.py    # Interactive chat")
    print("  python src/langchain_examples.py          # See examples")
    print("\nExample commands:")
    print("  'Discover bulbs on the network'")
    print("  'Turn on the light'")
    print("  'Set brightness to 50%'")
    print("  'Change color to red'")
    print("  'Apply warm preset'")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
