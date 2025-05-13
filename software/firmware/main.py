from machine import Pin
import sys

# Configure the pins - ATM the number are inverted
usb_ports = {
    'usb3': Pin(0, Pin.OUT),
    'usb2': Pin(1, Pin.OUT),
    'usb1': Pin(2, Pin.OUT),
}

# Function to print the current state of all pins
def print_status():
    print("Pin status:")
    for name, port in usb_ports.items():
        state = "ON" if port.value() else "OFF"
        print(f"  {name}: {state}")

def print_help():
    print("Commands:")
    print("  on usbX - Turn on USB port")
    print("  off usbX - Turn off USB port")
    print("  status - Show current status of all ports")
    print("  help - Show this help message")


# Function to process serial commands
def process_command(cmd):
    cmd = cmd.strip().lower()
    
    if cmd == 'status':
        print_status()
    elif cmd == 'help':
        print_help()
    elif cmd.startswith('on '):
        _, name = cmd.split(' ', 1)
        if name in usb_ports:
            usb_ports[name].value(1)
            print(f"{name} turned ON.")
        elif name == 'all':
            for port in usb_ports.values():
                port.value(1)
            print("All USB ports turned ON.")
        else:
            print(f"Invalid pin name: {name}")
    elif cmd.startswith('off '):
        _, name = cmd.split(' ', 1)
        if name in usb_ports:
            usb_ports[name].value(0)
            print(f"{name} turned OFF.")
        elif name == 'all':
            for port in usb_ports.values():
                port.value(0)
            print("All USB ports turned OFF.")
        else:
            print(f"Invalid pin name: {name}")
    else:
        print("Unknown command. Use: on/off pin1|pin2|pin3 or status.")

# Main loop
print("Ready. Commands: on usbX, off usbX, status")
while True:
    try:
        line = sys.stdin.readline()
        if line:
            process_command(line)
    except KeyboardInterrupt:
        print("Interrupted.")
        break
