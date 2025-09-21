#!/usr/bin/env python3
"""
Setup script for the General Purpose LangChain Agent
"""

import os
import sys
import subprocess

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
    print("Installing requirements...")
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

def test_imports():
    """Test if all modules can be imported"""
    print("Testing imports...")
    try:
        # Test basic imports
        from src.agents.main_agent import GeneralAgent
        from src.tools.tool_manager import get_tool_manager
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error importing: {e}")
        return False

def test_agent_creation():
    """Test if the agent can be created"""
    print("Testing agent creation...")
    try:
        from src.agents.main_agent import GeneralAgent
        agent = GeneralAgent()
        print("✓ Agent created successfully")
        return True
    except ValueError as e:
        print(f"✗ Agent creation failed (API key issue): {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error creating agent: {e}")
        return False

def create_env_file():
    """Create a .env file for the API key"""
    env_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Specify model (defaults to gpt-4)
OPENAI_MODEL=gpt-4

# Optional: Set temperature (0.0 to 2.0, defaults to 0.7)
OPENAI_TEMPERATURE=0.7

# Optional: OpenWeatherMap API key for weather functionality
OPENWEATHER_API_KEY=your_openweather_api_key_here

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
        print(f"  Please edit {env_file} and add your API keys")
        return True
    except Exception as e:
        print(f"✗ Failed to create {env_file}: {e}")
        return False

def main():
    """Main setup function"""
    print("=== General Purpose LangChain Agent Setup ===\n")
    
    # Check if we're in the right directory
    if not os.path.exists("src/main.py"):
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
    
    print("\n3. Testing imports...")
    if not test_imports():
        return False
    
    print("\n4. Testing agent creation...")
    if not test_agent_creation():
        return False
    
    print("\n✓ Setup completed successfully!")
    print("\nYou can now use the agent:")
    print("  python src/main.py                    # Interactive chat")
    print("  python src/examples/general_examples.py  # See examples")
    print("\nExample commands:")
    print("  'Discover bulbs on the network'")
    print("  'Turn on the light'")
    print("  'Calculate 15 * 23 + 45'")
    print("  'Search the web for Python tutorials'")
    print("  'What's the weather in New York?'")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
