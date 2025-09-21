# Simple OpenAI Agent

A flexible and easy-to-use OpenAI agent framework for various tasks including coding, writing, and general assistance.

## Features

- **SimpleAgent**: Basic conversational agent with context memory
- **CodeAgent**: Specialized for programming tasks, code review, and debugging
- **WritingAgent**: Specialized for content creation and text editing
- **TaskAgent**: Customizable agent for specific domains
- **Streaming Support**: Real-time response streaming
- **Conversation History**: Maintains context across multiple interactions
- **Easy Setup**: Simple configuration and setup process

## Quick Start

### 1. Setup

```bash
# Install dependencies
pip install -r src/requirements.txt

# Set up your OpenAI API key
export OPENAI_API_KEY="your-api-key-here"
# OR create a .env file with your key
echo "OPENAI_API_KEY=your-api-key-here" > .env
```

### 2. Basic Usage

```python
from agent import SimpleAgent

# Create an agent
agent = SimpleAgent()

# Set behavior
agent.add_system_message("You are a helpful assistant.")

# Chat
response = agent.chat("Hello, how are you?")
print(response)
```

### 3. Run Examples

```bash
# Interactive chat
python src/agent.py

# See all examples
python src/example_usage.py

# Setup and test
python src/setup_agent.py
```

## Agent Types

### SimpleAgent
Basic conversational agent with memory:

```python
from agent import SimpleAgent

agent = SimpleAgent()
agent.add_system_message("You are a helpful assistant.")
response = agent.chat("What is Python?")
```

### CodeAgent
Specialized for programming tasks:

```python
from agent import CodeAgent

code_agent = CodeAgent()

# Generate code
code = code_agent.generate_code("A function to sort a list", "python")

# Review code
review = code_agent.review_code("""
def sort_list(lst):
    return sorted(lst)
""", "python")

# Debug code
debug = code_agent.debug_code(code, "TypeError: unsupported operand", "python")
```

### WritingAgent
Specialized for content creation:

```python
from agent import WritingAgent

writing_agent = WritingAgent()

# Write content
article = writing_agent.write_content("AI in healthcare", "article", "medium")

# Edit text
edited = writing_agent.edit_text("Hello world", "Make this more formal")
```

### TaskAgent
Customizable for specific domains:

```python
from agent import TaskAgent

# Create a math tutor
math_agent = TaskAgent("helping students learn mathematics")
response = math_agent.execute_task("Explain calculus")

# Create a cooking assistant
cooking_agent = TaskAgent("helping with cooking and recipes")
recipe = cooking_agent.execute_task("How do I make pasta?")
```

## Advanced Features

### Streaming Responses
Get real-time responses:

```python
agent = SimpleAgent()
response = agent.chat("Tell me a story", stream=True)
```

### Conversation History
Access and manage conversation history:

```python
# Get history
history = agent.get_history()

# Save conversation
agent.save_conversation("conversation.json")

# Load conversation
agent.load_conversation("conversation.json")

# Clear history
agent.clear_history()
```

### Custom Configuration
Configure the agent behavior:

```python
agent = SimpleAgent(
    model="gpt-3.5-turbo",  # Use different model
    temperature=0.5,         # Lower temperature for more focused responses
    max_tokens=500          # Limit response length
)
```

## Configuration

### Environment Variables
Create a `.env` file or set environment variables:

```bash
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4
OPENAI_TEMPERATURE=0.7
```

### Model Options
- `gpt-4`: Most capable, slower, more expensive
- `gpt-3.5-turbo`: Fast, cost-effective, good for most tasks
- `gpt-4-turbo`: Balanced performance and cost

## Examples

### Interactive Chat
```bash
python src/agent.py
```

### Code Review
```python
from agent import CodeAgent

agent = CodeAgent()
code = """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
"""

review = agent.review_code(code, "python")
print(review)
```

### Content Generation
```python
from agent import WritingAgent

agent = WritingAgent()
content = agent.write_content(
    "The future of artificial intelligence",
    "blog_post",
    "long"
)
print(content)
```

## Requirements

- Python 3.7+
- OpenAI API key
- Internet connection

## Installation

```bash
# Clone or download the project
cd agentic-security-cursor

# Install dependencies
pip install -r src/requirements.txt

# Set up API key
export OPENAI_API_KEY="your-key-here"
```

## Troubleshooting

### API Key Issues
- Make sure your OpenAI API key is valid
- Check that you have sufficient credits
- Verify the key is set correctly in environment variables

### Connection Issues
- Ensure you have internet connectivity
- Check OpenAI service status
- Verify your API key permissions

### Model Issues
- Some models may not be available in all regions
- Check your OpenAI account for model access
- Try different models if one fails

## License

This project is open source and available under the MIT License.
