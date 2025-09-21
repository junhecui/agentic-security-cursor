import json
import socket
import time

import yeelight

print("Yeelight library imported successfully")

class YeelightSocket:
    """Raw socket communication with Yeelight bulbs"""
    
    def __init__(self, ip_address, port=55443):
        self.ip = ip_address
        self.port = port
        self.sock = None
    
    def connect(self):
        """Connect to the bulb"""
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.settimeout(5)  # 5 second timeout
            self.sock.connect((self.ip, self.port))
            print(f"Connected to bulb at {self.ip}:{self.port}")
            return True
        except Exception as e:
            print(f"Failed to connect to {self.ip}:{self.port} - {e}")
            return False
    
    def send_command(self, method, params=None, command_id=1):
        """Send a command to the bulb"""
        if not self.sock:
            print("Not connected to bulb")
            return None
        
        command = {
            "id": command_id,
            "method": method
        }
        if params:
            command["params"] = params
        
        try:
            message = json.dumps(command) + "\r\n"
            self.sock.send(message.encode("utf-8"))
            
            # Read response
            response = self.sock.recv(1024).decode("utf-8")
            return json.loads(response)
        except Exception as e:
            print(f"Error sending command: {e}")
            return None
    
    def turn_on(self, effect="smooth", duration=500):
        """Turn on the bulb"""
        return self.send_command("set_power", ["on", effect, duration])
    
    def turn_off(self, effect="smooth", duration=500):
        """Turn off the bulb"""
        return self.send_command("set_power", ["off", effect, duration])
    
    def set_brightness(self, brightness, effect="smooth", duration=500):
        """Set brightness (1-100)"""
        return self.send_command("set_bright", [brightness, effect, duration])
    
    def set_rgb(self, r, g, b, effect="smooth", duration=500):
        """Set RGB color"""
        # Convert RGB to integer value
        rgb_value = (r << 16) | (g << 8) | b
        return self.send_command("set_rgb", [rgb_value, effect, duration])
    
    def get_properties(self, *property_names):
        """Get bulb properties"""
        if not property_names:
            property_names = ["power", "bright", "rgb", "color_mode", "ct", "hue", "sat", "name"]
        return self.send_command("get_prop", [property_names])
    
    def close(self):
        """Close the connection"""
        if self.sock:
            self.sock.close()
            self.sock = None

def discover_bulbs():
    """Discover Yeelight bulbs on the network"""
    print("Discovering Yeelight bulbs...")
    bulbs = yeelight.discover_bulbs()
    
    if not bulbs:
        print("No Yeelight bulbs found. Make sure:")
        print("1. Bulb is connected to WiFi")
        print("2. Developer mode is enabled in Yeelight app")
        print("3. LAN Control is turned on")
        return None
    
    print(f"Found {len(bulbs)} bulb(s):")
    for i, bulb_info in enumerate(bulbs):
        print(f"  {i+1}. IP: {bulb_info['ip']}, Name: {bulb_info['capabilities'].get('name', 'Unknown')}")
    
    return bulbs

def connect_to_bulb(ip_address):
    """Connect to a specific Yeelight bulb"""
    try:
        print(f"Connecting to bulb at {ip_address}...")
        bulb = yeelight.Bulb(ip_address)
        
        # Test connection by getting properties
        properties = bulb.get_properties()
        print(f"Connected! Bulb properties: {properties}")
        
        return bulb
    except Exception as e:
        print(f"Failed to connect to {ip_address}: {e}")
        return None

def control_bulb(bulb):
    """Demonstrate basic bulb control using yeelight library"""
    if not bulb:
        return
    
    try:
        print("\n--- Yeelight Library Control Demo ---")
        
        # Turn on
        print("Turning on...")
        bulb.turn_on()
        time.sleep(1)
        
        # Set brightness
        print("Setting brightness to 50%...")
        bulb.set_brightness(50)
        time.sleep(1)
        
        # Set color (red)
        print("Setting color to red...")
        bulb.set_rgb(255, 0, 0)
        time.sleep(2)
        
        # Set color (blue)
        print("Setting color to blue...")
        bulb.set_rgb(0, 0, 255)
        time.sleep(2)
        
        # Turn off
        print("Turning off...")
        bulb.turn_off()
        
        print("Demo completed!")
        
    except Exception as e:
        print(f"Error controlling bulb: {e}")

def control_bulb_socket(ip_address):
    """Demonstrate bulb control using raw socket communication"""
    print(f"\n--- Raw Socket Control Demo ({ip_address}) ---")
    
    # Create socket connection
    bulb_socket = YeelightSocket(ip_address)
    
    if not bulb_socket.connect():
        return
    
    try:
        # Get initial properties
        print("Getting bulb properties...")
        props = bulb_socket.get_properties()
        print(f"Properties: {props}")
        
        # Turn on
        print("Turning on...")
        response = bulb_socket.turn_on()
        print(f"Response: {response}")
        time.sleep(1)
        
        # Set brightness
        print("Setting brightness to 70%...")
        response = bulb_socket.set_brightness(100)
        print(f"Response: {response}")
        time.sleep(1)
        
        # Set color (green)
        print("Setting color to green...")
        response = bulb_socket.set_rgb(0, 255, 0)
        print(f"Response: {response}")
        time.sleep(2)
        
        # Set color (purple)
        print("Setting color to purple...")
        response = bulb_socket.set_rgb(255, 0, 255)
        print(f"Response: {response}")
        time.sleep(2)
        
        # Turn off
        print("Turning off...")
        response = bulb_socket.turn_off()
        print(f"Response: {response}")
        
        print("Socket demo completed!")
        
    except Exception as e:
        print(f"Error controlling bulb via socket: {e}")
    finally:
        bulb_socket.close()

if __name__ == "__main__":
    # Your specific bulb IP
    BULB_IP = "192.168.8.144"
    
    print("=== Yeelight Connection Methods Demo ===\n")
    
    # Method 1: Raw Socket Communication (Your approach)
    print("1. Testing Raw Socket Communication...")
    control_bulb_socket(BULB_IP)
    
    print("\n" + "="*50 + "\n")
    
    # Method 2: Yeelight Library (Auto-discovery)
    print("2. Testing Yeelight Library (Auto-discovery)...")
    bulbs = discover_bulbs()
    
    if bulbs:
        # Use the first discovered bulb
        bulb_ip = bulbs[0]['ip']
        bulb = connect_to_bulb(bulb_ip)
        control_bulb(bulb)
    else:
        # Method 3: Manual connection with library
        print("\n3. Testing Manual Library Connection...")
        bulb = connect_to_bulb(BULB_IP)
        if bulb:
            control_bulb(bulb)
    
    print("\n=== Demo Complete ===")
    print("\nBoth methods work:")
    print("- Raw socket: Direct control, more control over responses")
    print("- Yeelight library: Easier to use, auto-discovery, better error handling")