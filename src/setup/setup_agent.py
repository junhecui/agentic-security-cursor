#!/usr/bin/env python3
"""
Setup script for the OpenAI Agent
This script helps you set up the agent with your API key.
"""

import os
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

def create_env_file():
    """Create a .env file for the API key"""
    env_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Specify model (defaults to gpt-4)
OPENAI_MODEL=gpt-4

# Optional: Set temperature (0.0 to 2.0, defaults to 0.7)
OPENAI_TEMPERATURE=0.7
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

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        import subprocess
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

def test_agent():
    """Test if the agent works"""
    print("Testing agent...")
    try:
        from agent import SimpleAgent

        # Try to create an agent (this will fail if no API key)
        agent = SimpleAgent()
        print("✓ Agent created successfully")
        
        # Try a simple test
        response = agent.chat("Say 'Hello, I am working!'")
        print(f"✓ Agent response: {response}")
        return True
        
    except ValueError as e:
        print(f"✗ Agent test failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error testing agent: {e}")
        return False

def main():
    """Main setup function"""
    print("=== OpenAI Agent Setup ===\n")
    
    # Check if we're in the right directory
    if not os.path.exists("src/agent.py"):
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
    
    print("\n3. Testing agent...")
    if not test_agent():
        return False
    
    print("\n✓ Setup completed successfully!")
    print("\nYou can now use the agent:")
    print("  python src/agent.py          # Interactive chat")
    print("  python src/example_usage.py  # See examples")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
