import threading
import time

# Shared memory (a dictionary with one key 'x')
shared_memory = {'x': 0}

# Lock to synchronize access to shared_memory
lock = threading.Lock()

def write_thread(value, delay):
    """
    Waits for 'delay' seconds and then writes 'value' to shared memory.
    """
    time.sleep(delay)
    with lock:
        shared_memory['x'] = value
        print(f"Written: {value}")

def read_thread(delay):
    """
    Waits for 'delay' seconds and then reads 'x' from shared memory.
    """
    time.sleep(delay)
    # No lock used here – just for demonstration of potential race condition
    print(f"Read: {shared_memory['x']}")

# Start a thread that writes value 5 after 1 second
threading.Thread(target=write_thread, args=(5, 1)).start()

# Start a thread that reads the value after 2 seconds
threading.Thread(target=read_thread, args=(2,)).start()
