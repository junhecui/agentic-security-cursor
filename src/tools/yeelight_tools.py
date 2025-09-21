#!/usr/bin/env python3
"""
LangChain Tools for Yeelight Control
This module provides LangChain tools for controlling Yeelight smart bulbs.
"""

import json
import socket
import time
from typing import Any, Dict, List, Optional

import yeelight
from langchain.tools import BaseTool
from pydantic import BaseModel, Field


class YeelightControlInput(BaseModel):
    """Input schema for Yeelight control tools"""
    ip_address: str = Field(description="IP address of the Yeelight bulb")
    brightness: Optional[int] = Field(default=None, description="Brightness level (1-100)")
    red: Optional[int] = Field(default=None, description="Red component (0-255)")
    green: Optional[int] = Field(default=None, description="Green component (0-255)")
    blue: Optional[int] = Field(default=None, description="Blue component (0-255)")
    effect: Optional[str] = Field(default="smooth", description="Transition effect (smooth, sudden)")
    duration: Optional[int] = Field(default=500, description="Transition duration in milliseconds")

class YeelightSocketTool(BaseTool):
    """Tool for raw socket communication with Yeelight bulbs"""
    name = "yeelight_socket_control"
    description = "Control Yeelight bulb using raw socket communication. Use this for direct control."
    args_schema = YeelightControlInput
    
    def _run(self, ip_address: str, brightness: Optional[int] = None, 
             red: Optional[int] = None, green: Optional[int] = None, blue: Optional[int] = None,
             effect: str = "smooth", duration: int = 500) -> str:
        """Execute the tool"""
        try:
            # Create socket connection
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            sock.connect((ip_address, 55443))
            
            results = []
            
            # Turn on if any control is requested
            if brightness is not None or red is not None or green is not None or blue is not None:
                turn_on_cmd = {
                    "id": 1,
                    "method": "set_power",
                    "params": ["on", effect, duration]
                }
                sock.send((json.dumps(turn_on_cmd) + "\r\n").encode("utf-8"))
                response = sock.recv(1024).decode("utf-8")
                results.append(f"Turn on: {json.loads(response)}")
            
            # Set brightness
            if brightness is not None:
                bright_cmd = {
                    "id": 2,
                    "method": "set_bright",
                    "params": [brightness, effect, duration]
                }
                sock.send((json.dumps(bright_cmd) + "\r\n").encode("utf-8"))
                response = sock.recv(1024).decode("utf-8")
                results.append(f"Set brightness to {brightness}%: {json.loads(response)}")
            
            # Set RGB color
            if red is not None and green is not None and blue is not None:
                rgb_value = (red << 16) | (green << 8) | blue
                rgb_cmd = {
                    "id": 3,
                    "method": "set_rgb",
                    "params": [rgb_value, effect, duration]
                }
                sock.send((json.dumps(rgb_cmd) + "\r\n").encode("utf-8"))
                response = sock.recv(1024).decode("utf-8")
                results.append(f"Set color to RGB({red}, {green}, {blue}): {json.loads(response)}")
            
            sock.close()
            return "Success: " + "; ".join(results)
            
        except Exception as e:
            return f"Error controlling bulb at {ip_address}: {str(e)}"

class YeelightLibraryTool(BaseTool):
    """Tool for controlling Yeelight bulbs using the yeelight library"""
    name = "yeelight_library_control"
    description = "Control Yeelight bulb using the yeelight library. Use this for easier control with better error handling."
    args_schema = YeelightControlInput
    
    def _run(self, ip_address: str, brightness: Optional[int] = None,
             red: Optional[int] = None, green: Optional[int] = None, blue: Optional[int] = None,
             effect: str = "smooth", duration: int = 500) -> str:
        """Execute the tool"""
        try:
            bulb = yeelight.Bulb(ip_address)
            results = []
            
            # Turn on if any control is requested
            if brightness is not None or red is not None or green is not None or blue is not None:
                bulb.turn_on()
                results.append("Turned on")
            
            # Set brightness
            if brightness is not None:
                bulb.set_brightness(brightness)
                results.append(f"Set brightness to {brightness}%")
            
            # Set RGB color
            if red is not None and green is not None and blue is not None:
                bulb.set_rgb(red, green, blue)
                results.append(f"Set color to RGB({red}, {green}, {blue})")
            
            return "Success: " + "; ".join(results)
            
        except Exception as e:
            return f"Error controlling bulb at {ip_address}: {str(e)}"

class YeelightDiscoveryTool(BaseTool):
    """Tool for discovering Yeelight bulbs on the network"""
    name = "yeelight_discovery"
    description = "Discover Yeelight bulbs on the local network"
    
    def _run(self) -> str:
        """Execute the tool"""
        try:
            bulbs = yeelight.discover_bulbs()
            if not bulbs:
                return "No Yeelight bulbs found. Make sure bulbs are connected to WiFi and LAN control is enabled."
            
            result = f"Found {len(bulbs)} bulb(s):\n"
            for i, bulb_info in enumerate(bulbs):
                result += f"{i+1}. IP: {bulb_info['ip']}\n"
                result += f"   Name: {bulb_info['capabilities'].get('name', 'Unknown')}\n"
                result += f"   Model: {bulb_info['capabilities'].get('model', 'Unknown')}\n"
                result += f"   Firmware: {bulb_info['capabilities'].get('fw_ver', 'Unknown')}\n\n"
            
            return result
            
        except Exception as e:
            return f"Error discovering bulbs: {str(e)}"

class YeelightStatusTool(BaseTool):
    """Tool for getting Yeelight bulb status"""
    name = "yeelight_status"
    description = "Get the current status of a Yeelight bulb"
    
    def _run(self, ip_address: str) -> str:
        """Execute the tool"""
        try:
            bulb = yeelight.Bulb(ip_address)
            properties = bulb.get_properties()
            
            status = f"Bulb Status at {ip_address}:\n"
            status += f"Power: {properties.get('power', 'Unknown')}\n"
            status += f"Brightness: {properties.get('bright', 'Unknown')}%\n"
            status += f"RGB: {properties.get('rgb', 'Unknown')}\n"
            status += f"Color Mode: {properties.get('color_mode', 'Unknown')}\n"
            status += f"Name: {properties.get('name', 'Unknown')}\n"
            
            return status
            
        except Exception as e:
            return f"Error getting status from {ip_address}: {str(e)}"

class YeelightPresetTool(BaseTool):
    """Tool for applying preset lighting scenarios"""
    name = "yeelight_preset"
    description = "Apply preset lighting scenarios like 'warm', 'cool', 'party', 'relax', 'focus'"
    
    def _run(self, ip_address: str, preset: str) -> str:
        """Execute the tool"""
        presets = {
            "warm": {"brightness": 80, "rgb": (255, 147, 41)},  # Warm white
            "cool": {"brightness": 90, "rgb": (173, 216, 230)},  # Cool white
            "party": {"brightness": 100, "rgb": (255, 0, 255)},  # Magenta
            "relax": {"brightness": 30, "rgb": (255, 182, 193)},  # Pink
            "focus": {"brightness": 100, "rgb": (255, 255, 255)},  # Bright white
            "night": {"brightness": 10, "rgb": (25, 25, 112)},  # Dark blue
            "sunset": {"brightness": 60, "rgb": (255, 69, 0)},  # Orange
            "forest": {"brightness": 70, "rgb": (34, 139, 34)},  # Green
        }
        
        if preset.lower() not in presets:
            available = ", ".join(presets.keys())
            return f"Unknown preset '{preset}'. Available presets: {available}"
        
        try:
            bulb = yeelight.Bulb(ip_address)
            bulb.turn_on()
            
            settings = presets[preset.lower()]
            bulb.set_brightness(settings["brightness"])
            bulb.set_rgb(*settings["rgb"])
            
            return f"Applied '{preset}' preset: {settings['brightness']}% brightness, RGB{settings['rgb']}"
            
        except Exception as e:
            return f"Error applying preset to {ip_address}: {str(e)}"

# List of all available tools
YEELIGHT_TOOLS = [
    YeelightSocketTool(),
    YeelightLibraryTool(),
    YeelightDiscoveryTool(),
    YeelightStatusTool(),
    YeelightPresetTool(),
]

def get_yeelight_tools():
    """Get all Yeelight tools for LangChain agent"""
    return YEELIGHT_TOOLS
