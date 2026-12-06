import threading
import time
import random

class Server:
    def __init__(self):
        # Flag to indicate if the server is alive
        self.alive = True

    def heartbeat(self):
        # Continuously print heartbeat status while server is alive
        while self.alive:
            print("Server: alive")
            time.sleep(2)  # Simulate heartbeat every 2 seconds
        print("Server: stopped!")  # Message after server goes down

class Monitor:
    def __init__(self, server):
        # Monitor holds a reference to the server
        self.server = server

    def check_heartbeat(self):
        # Check the server heartbeat up to 5 times
        for i in range(5):
            print(f"Monitor: Checking heartbeat {i+1}/5")
            # Simulate 20% chance of server failure
            if random.random() < 0.2:
                self.server.alive = False
                print("Monitor: Server failure detected!")
                return  # Stop monitoring on failure
            time.sleep(3)  # Wait before next check
        print("Monitor: Server healthy.")

# Main simulation
if __name__ == "__main__":
    server = Server()                 # Create server instance
    monitor = Monitor(server)        # Link monitor to the server

    # Start heartbeat in a separate thread
    heartbeat_thread = threading.Thread(target=server.heartbeat)
    heartbeat_thread.start()

    # Monitor runs in main thread
    monitor.check_heartbeat()
