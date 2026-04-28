import time
import os
import subprocess
import sys
from pynput import keyboard

# Configuration
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Note: User renamed the image to monkey.jpg in their environment
IMAGE_PATH = os.path.join(SCRIPT_DIR, "monkey.jpg")
# "зшмщ" handles the case where user types "pivo" keys while in Russian layout
KEYWORDS = ["пив", "piv", "зшм", "gbd"]
BUFFER_SIZE = 10 

char_buffer = []

def suspend_system():
    """Suspends the system using systemctl."""
    # Uncomment the next line to enable suspension
    print("Suspending system...")
    try:
        subprocess.run(["systemctl", "suspend"], check=True)
    except Exception as e:
        print(f"Error suspending system: {e}")

def open_monkey_image():
    print(f"Opening image: {IMAGE_PATH}")
    if os.path.exists(IMAGE_PATH):
        try:
            # Check if running under sudo
            sudo_user = os.environ.get('SUDO_USER')
            if sudo_user:
                print(f"Opening as user: {sudo_user}")
                subprocess.Popen(["sudo", "-u", sudo_user, "xdg-open", IMAGE_PATH])
            else:
                subprocess.Popen(["xdg-open", IMAGE_PATH])
        except Exception as e:
            print(f"Failed to open image: {e}")
    else:
        print(f"Monkey image not found at {IMAGE_PATH}!")

def on_press(key):
    global char_buffer
    
    try:
        # Handle Backspace
        if key == keyboard.Key.backspace:
            if char_buffer:
                char_buffer.pop()
                print(f"Backspace. Buffer: {char_buffer}")
        
        # Handle characters
        elif hasattr(key, 'char') and key.char:
            c = key.char.lower()
            char_buffer.append(c)
            print(f"Appended '{c}'. Buffer: {char_buffer}")
            
    except AttributeError:
        pass

    # Keep buffer at a reasonable size
    if len(char_buffer) > BUFFER_SIZE:
        char_buffer = char_buffer[-BUFFER_SIZE:]

    current_string = "".join(char_buffer)

    for keyword in KEYWORDS:
        if keyword in current_string:
            print(f"Keyword '{keyword}' detected!")
            char_buffer = [] 
            
            open_monkey_image()
            time.sleep(2)
            suspend_system()
            break

def main():
    print("Starting Monkey Pivo Monitor...")
    print(f"Watching for keywords: {KEYWORDS}")
    print("Press Ctrl+C to stop.")

    # Collect events until released
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

if __name__ == "__main__":
    main()
