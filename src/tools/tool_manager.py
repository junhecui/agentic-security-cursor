#!/usr/bin/env python3
"""
Tool Manager for General Purpose LangChain Agent
This module manages different categories of tools and provides easy access.
"""

from typing import Any, Dict, List, Optional

from langchain.tools import BaseTool

from general_tools import get_general_tools
from yeelight_tools import get_yeelight_tools


class ToolManager:
    """Manages different categories of tools for the agent"""
    
    def __init__(self):
        self.tool_categories = {
            "yeelight": {
                "name": "Yeelight Smart Bulb Control",
                "description": "Tools for controlling Yeelight smart bulbs",
                "tools": get_yeelight_tools(),
                "enabled": True
            },
            "general": {
                "name": "General Purpose Tools",
                "description": "Utility tools for common tasks",
                "tools": get_general_tools(),
                "enabled": True
            }
        }
    
    def get_all_tools(self) -> List[BaseTool]:
        """Get all enabled tools from all categories"""
        all_tools = []
        for category in self.tool_categories.values():
            if category["enabled"]:
                all_tools.extend(category["tools"])
        return all_tools
    
    def get_tools_by_category(self, category: str) -> List[BaseTool]:
        """Get tools from a specific category"""
        if category in self.tool_categories and self.tool_categories[category]["enabled"]:
            return self.tool_categories[category]["tools"]
        return []
    
    def get_available_categories(self) -> Dict[str, Dict[str, Any]]:
        """Get information about available tool categories"""
        return {
            name: {
                "name": info["name"],
                "description": info["description"],
                "tool_count": len(info["tools"]),
                "enabled": info["enabled"]
            }
            for name, info in self.tool_categories.items()
        }
    
    def enable_category(self, category: str) -> bool:
        """Enable a tool category"""
        if category in self.tool_categories:
            self.tool_categories[category]["enabled"] = True
            return True
        return False
    
    def disable_category(self, category: str) -> bool:
        """Disable a tool category"""
        if category in self.tool_categories:
            self.tool_categories[category]["enabled"] = False
            return True
        return False
    
    def get_tool_by_name(self, tool_name: str) -> Optional[BaseTool]:
        """Get a specific tool by name"""
        for category in self.tool_categories.values():
            if category["enabled"]:
                for tool in category["tools"]:
                    if tool.name == tool_name:
                        return tool
        return None
    
    def get_tools_info(self) -> str:
        """Get a formatted string with information about all tools"""
        info = "Available Tools:\n\n"
        
        for category_name, category_info in self.tool_categories.items():
            if category_info["enabled"]:
                info += f"📁 {category_info['name']}\n"
                info += f"   {category_info['description']}\n"
                info += f"   Tools: {len(category_info['tools'])}\n"
                
                for tool in category_info["tools"]:
                    info += f"   - {tool.name}: {tool.description}\n"
                info += "\n"
        
        return info
    
    def add_custom_tools(self, category: str, tools: List[BaseTool], 
                        name: str = None, description: str = None):
        """Add custom tools to a new or existing category"""
        if category not in self.tool_categories:
            self.tool_categories[category] = {
                "name": name or category.title(),
                "description": description or f"Custom tools for {category}",
                "tools": [],
                "enabled": True
            }
        
        self.tool_categories[category]["tools"].extend(tools)
    
    def remove_category(self, category: str) -> bool:
        """Remove a tool category"""
        if category in self.tool_categories:
            del self.tool_categories[category]
            return True
        return False

# Global tool manager instance
tool_manager = ToolManager()

def get_tool_manager() -> ToolManager:
    """Get the global tool manager instance"""
    return tool_manager

def get_all_tools() -> List[BaseTool]:
    """Convenience function to get all tools"""
    return tool_manager.get_all_tools()

def get_tools_by_category(category: str) -> List[BaseTool]:
    """Convenience function to get tools by category"""
    return tool_manager.get_tools_by_category(category)
