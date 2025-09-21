#!/usr/bin/env python3
"""
Main General Purpose LangChain Agent
A powerful, general-purpose agent that can handle various tasks including
smart home control, web search, file operations, calculations, and more.
"""

import os
from typing import List, Optional
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

from tools.tool_manager import get_tool_manager

class GeneralAgent:
    """General purpose LangChain agent with multiple tool categories"""
    
    def __init__(self, 
                 api_key: Optional[str] = None,
                 model: str = "gpt-4",
                 temperature: float = 0.7,
                 enabled_categories: Optional[List[str]] = None):
        """
        Initialize the general purpose agent
        
        Args:
            api_key: OpenAI API key
            model: OpenAI model to use
            temperature: Sampling temperature
            enabled_categories: List of tool categories to enable (None = all)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY environment variable.")
        
        self.llm = ChatOpenAI(
            api_key=self.api_key,
            model=model,
            temperature=temperature
        )
        
        # Initialize tool manager
        self.tool_manager = get_tool_manager()
        
        # Enable/disable categories
        if enabled_categories:
            for category in self.tool_manager.tool_categories:
                if category in enabled_categories:
                    self.tool_manager.enable_category(category)
                else:
                    self.tool_manager.disable_category(category)
        
        # Get tools
        self.tools = self.tool_manager.get_all_tools()
        
        # Create prompt template
        self.prompt = self._create_prompt()
        
        # Create memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Create agent
        self.agent = create_openai_tools_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt
        )
        
        # Create agent executor
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            handle_parsing_errors=True
        )
    
    def _create_prompt(self) -> ChatPromptTemplate:
        """Create the prompt template for the agent"""
        categories_info = self.tool_manager.get_available_categories()
        
        system_message = f"""You are a helpful AI assistant with access to various tools and capabilities.

You have access to the following tool categories:

"""
        
        for category_name, category_info in categories_info.items():
            if category_info["enabled"]:
                system_message += f"📁 {category_info['name']} ({category_info['tool_count']} tools)\n"
                system_message += f"   {category_info['description']}\n\n"
        
        system_message += """You can help with a wide variety of tasks including:

🔧 **Smart Home Control:**
- Control Yeelight smart bulbs (turn on/off, change colors, adjust brightness)
- Discover and manage smart devices
- Apply lighting presets and scenarios

🌐 **Web & Information:**
- Search the web for current information
- Get weather information for any city
- Look up facts and data

📁 **File Operations:**
- Read and write text files
- Analyze file contents
- Manage documents

🧮 **Calculations & Analysis:**
- Perform mathematical calculations
- Analyze text and data
- Execute Python code (safely)

⏰ **System & Utilities:**
- Get current time and system information
- Perform various utility tasks

**Guidelines:**
- Always be helpful and explain what you're doing
- Use the most appropriate tool for each task
- If you need to control smart devices, first try to discover them
- For calculations, use the calculator tool
- For web searches, provide relevant and current information
- Be careful with file operations and code execution
- If a task requires multiple steps, break it down clearly

You can handle complex, multi-step tasks by using multiple tools in sequence. Always explain your reasoning and provide clear results.
"""
        
        return ChatPromptTemplate.from_messages([
            ("system", system_message),
            ("user", "{input}"),
            MessagesPlaceholder(variable_name="chat_history"),
            ("assistant", "{agent_scratchpad}")
        ])
    
    def chat(self, message: str) -> str:
        """Chat with the agent"""
        try:
            response = self.agent_executor.invoke({"input": message})
            return response["output"]
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_available_tools(self) -> str:
        """Get information about available tools"""
        return self.tool_manager.get_tools_info()
    
    def enable_category(self, category: str) -> bool:
        """Enable a tool category"""
        success = self.tool_manager.enable_category(category)
        if success:
            self._refresh_agent()
        return success
    
    def disable_category(self, category: str) -> bool:
        """Disable a tool category"""
        success = self.tool_manager.disable_category(category)
        if success:
            self._refresh_agent()
        return success
    
    def _refresh_agent(self):
        """Refresh the agent with updated tools"""
        self.tools = self.tool_manager.get_all_tools()
        self.prompt = self._create_prompt()
        
        # Recreate agent with updated tools and prompt
        self.agent = create_openai_tools_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt
        )
        
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            handle_parsing_errors=True
        )
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.memory.clear()
    
    def get_memory(self) -> List:
        """Get conversation memory"""
        return self.memory.chat_memory.messages
    
    def add_custom_tools(self, category: str, tools: List, 
                        name: str = None, description: str = None):
        """Add custom tools to the agent"""
        self.tool_manager.add_custom_tools(category, tools, name, description)
        self._refresh_agent()

class SmartHomeAgent(GeneralAgent):
    """Specialized agent focused on smart home control"""
    
    def __init__(self, **kwargs):
        super().__init__(enabled_categories=["yeelight"], **kwargs)
    
    def control_light(self, command: str) -> str:
        """Control smart lights with natural language"""
        return self.chat(f"Control the smart light: {command}")
    
    def discover_devices(self) -> str:
        """Discover smart devices on the network"""
        return self.chat("Discover all smart devices on the network")

class ProductivityAgent(GeneralAgent):
    """Specialized agent focused on productivity tasks"""
    
    def __init__(self, **kwargs):
        super().__init__(enabled_categories=["general"], **kwargs)
    
    def calculate(self, expression: str) -> str:
        """Perform calculations"""
        return self.chat(f"Calculate: {expression}")
    
    def search_web(self, query: str) -> str:
        """Search the web"""
        return self.chat(f"Search the web for: {query}")
    
    def analyze_text(self, text: str) -> str:
        """Analyze text"""
        return self.chat(f"Analyze this text: {text}")

def main():
    """Interactive demo of the general purpose agent"""
    print("=== General Purpose LangChain Agent Demo ===\n")
    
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
