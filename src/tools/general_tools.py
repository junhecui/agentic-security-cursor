#!/usr/bin/env python3
"""
General Purpose Tools for LangChain Agent
This module provides various utility tools for a general-purpose agent.
"""

import datetime
import json
import os
import platform
import subprocess
from typing import Any, Dict, List, Optional

import requests
from langchain.tools import BaseTool
from pydantic import BaseModel, Field


# Utility Tools
class CalculatorInput(BaseModel):
    """Input schema for calculator tool"""
    expression: str = Field(description="Mathematical expression to evaluate")

class CalculatorTool(BaseTool):
    """Tool for performing mathematical calculations"""
    name = "calculator"
    description = "Perform mathematical calculations. Input should be a valid mathematical expression."
    args_schema = CalculatorInput
    
    def _run(self, expression: str) -> str:
        """Execute the calculation"""
        try:
            # Simple evaluation for basic math (be careful with this in production)
            # For production, consider using a safer math parser
            result = eval(expression)
            return f"Result: {result}"
        except Exception as e:
            return f"Error calculating '{expression}': {str(e)}"

class TimeInput(BaseModel):
    """Input schema for time tool"""
    timezone: Optional[str] = Field(default=None, description="Timezone (e.g., 'UTC', 'America/New_York')")

class TimeTool(BaseTool):
    """Tool for getting current time"""
    name = "get_time"
    description = "Get current time. Optionally specify timezone."
    args_schema = TimeInput
    
    def _run(self, timezone: Optional[str] = None) -> str:
        """Get current time"""
        try:
            if timezone:
                import pytz
                tz = pytz.timezone(timezone)
                current_time = datetime.datetime.now(tz)
            else:
                current_time = datetime.datetime.now()
            
            return f"Current time: {current_time.strftime('%Y-%m-%d %H:%M:%S %Z')}"
        except Exception as e:
            return f"Error getting time: {str(e)}"

class WeatherInput(BaseModel):
    """Input schema for weather tool"""
    city: str = Field(description="City name to get weather for")
    api_key: Optional[str] = Field(default=None, description="OpenWeatherMap API key")

class WeatherTool(BaseTool):
    """Tool for getting weather information"""
    name = "get_weather"
    description = "Get current weather for a city. Requires OpenWeatherMap API key."
    args_schema = WeatherInput
    
    def _run(self, city: str, api_key: Optional[str] = None) -> str:
        """Get weather information"""
        try:
            api_key = api_key or os.getenv("OPENWEATHER_API_KEY")
            if not api_key:
                return "Error: OpenWeatherMap API key not provided. Set OPENWEATHER_API_KEY environment variable."
            
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            response = requests.get(url)
            
            if response.status_code == 200:
                data = response.json()
                weather = data['weather'][0]['description']
                temp = data['main']['temp']
                humidity = data['main']['humidity']
                return f"Weather in {city}: {weather}, {temp}°C, humidity {humidity}%"
            else:
                return f"Error getting weather: {response.status_code}"
        except Exception as e:
            return f"Error getting weather: {str(e)}"

class FileReadInput(BaseModel):
    """Input schema for file read tool"""
    file_path: str = Field(description="Path to the file to read")

class FileReadTool(BaseTool):
    """Tool for reading files"""
    name = "read_file"
    description = "Read contents of a text file"
    args_schema = FileReadInput
    
    def _run(self, file_path: str) -> str:
        """Read file contents"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return f"File contents of {file_path}:\n{content}"
        except Exception as e:
            return f"Error reading file {file_path}: {str(e)}"

class FileWriteInput(BaseModel):
    """Input schema for file write tool"""
    file_path: str = Field(description="Path to the file to write")
    content: str = Field(description="Content to write to the file")

class FileWriteTool(BaseTool):
    """Tool for writing files"""
    name = "write_file"
    description = "Write content to a text file"
    args_schema = FileWriteInput
    
    def _run(self, file_path: str, content: str) -> str:
        """Write content to file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"Successfully wrote content to {file_path}"
        except Exception as e:
            return f"Error writing to file {file_path}: {str(e)}"

class SystemInfoTool(BaseTool):
    """Tool for getting system information"""
    name = "system_info"
    description = "Get system information (OS, Python version, etc.)"
    
    def _run(self) -> str:
        """Get system information"""
        try:
            info = {
                "OS": platform.system(),
                "OS Version": platform.version(),
                "Architecture": platform.architecture()[0],
                "Python Version": platform.python_version(),
                "Current Directory": os.getcwd(),
                "User": os.getenv("USER", "Unknown")
            }
            
            result = "System Information:\n"
            for key, value in info.items():
                result += f"{key}: {value}\n"
            
            return result
        except Exception as e:
            return f"Error getting system info: {str(e)}"

class WebSearchInput(BaseModel):
    """Input schema for web search tool"""
    query: str = Field(description="Search query")
    num_results: int = Field(default=5, description="Number of results to return")

class WebSearchTool(BaseTool):
    """Tool for web search (requires DuckDuckGo)"""
    name = "web_search"
    description = "Search the web for information"
    args_schema = WebSearchInput
    
    def _run(self, query: str, num_results: int = 5) -> str:
        """Perform web search"""
        try:
            from duckduckgo_search import DDGS
            
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=num_results))
            
            if not results:
                return f"No results found for '{query}'"
            
            result_text = f"Search results for '{query}':\n\n"
            for i, result in enumerate(results, 1):
                result_text += f"{i}. {result['title']}\n"
                result_text += f"   {result['href']}\n"
                result_text += f"   {result['body']}\n\n"
            
            return result_text
        except ImportError:
            return "Error: duckduckgo-search package not installed. Run: pip install duckduckgo-search"
        except Exception as e:
            return f"Error searching web: {str(e)}"

class TextAnalysisInput(BaseModel):
    """Input schema for text analysis tool"""
    text: str = Field(description="Text to analyze")

class TextAnalysisTool(BaseTool):
    """Tool for basic text analysis"""
    name = "analyze_text"
    description = "Analyze text for word count, character count, and basic statistics"
    args_schema = TextAnalysisInput
    
    def _run(self, text: str) -> str:
        """Analyze text"""
        try:
            words = text.split()
            sentences = text.split('.')
            
            analysis = {
                "Character count": len(text),
                "Word count": len(words),
                "Sentence count": len([s for s in sentences if s.strip()]),
                "Average word length": sum(len(word) for word in words) / len(words) if words else 0,
                "Most common words": self._get_most_common_words(words, 5)
            }
            
            result = "Text Analysis:\n"
            for key, value in analysis.items():
                result += f"{key}: {value}\n"
            
            return result
        except Exception as e:
            return f"Error analyzing text: {str(e)}"
    
    def _get_most_common_words(self, words: List[str], n: int) -> List[str]:
        """Get most common words"""
        from collections import Counter

        # Remove common words and get most frequent
        common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should'}
        filtered_words = [word.lower().strip('.,!?;:"') for word in words if word.lower() not in common_words]
        counter = Counter(filtered_words)
        return [word for word, count in counter.most_common(n)]

class CodeExecutionInput(BaseModel):
    """Input schema for code execution tool"""
    code: str = Field(description="Python code to execute")
    timeout: int = Field(default=10, description="Timeout in seconds")

class CodeExecutionTool(BaseTool):
    """Tool for executing Python code (use with caution)"""
    name = "execute_code"
    description = "Execute Python code and return the result. Use with caution!"
    args_schema = CodeExecutionInput
    
    def _run(self, code: str, timeout: int = 10) -> str:
        """Execute Python code"""
        try:
            # Create a safe execution environment
            safe_globals = {
                '__builtins__': {
                    'print': print,
                    'len': len,
                    'str': str,
                    'int': int,
                    'float': float,
                    'list': list,
                    'dict': dict,
                    'tuple': tuple,
                    'set': set,
                    'min': min,
                    'max': max,
                    'sum': sum,
                    'abs': abs,
                    'round': round,
                    'sorted': sorted,
                    'reversed': reversed,
                    'enumerate': enumerate,
                    'zip': zip,
                    'range': range,
                    'type': type,
                    'isinstance': isinstance,
                    'hasattr': hasattr,
                    'getattr': getattr,
                    'setattr': setattr,
                }
            }
            
            # Execute the code
            result = eval(code, safe_globals)
            return f"Code executed successfully. Result: {result}"
        except Exception as e:
            return f"Error executing code: {str(e)}"

# List of all general tools
GENERAL_TOOLS = [
    CalculatorTool(),
    TimeTool(),
    WeatherTool(),
    FileReadTool(),
    FileWriteTool(),
    SystemInfoTool(),
    WebSearchTool(),
    TextAnalysisTool(),
    CodeExecutionTool(),
]

def get_general_tools():
    """Get all general purpose tools"""
    return GENERAL_TOOLS
