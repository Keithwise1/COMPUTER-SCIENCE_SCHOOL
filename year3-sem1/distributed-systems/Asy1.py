import Pyro4
import time

@Pyro4.expose
class Greeting:
    def say_hello(self, name):
        time.sleep(5)  # Simulate a delay in processing
        return f"Hello, {name}!"

# Setup the daemon and the name server
daemon = Pyro4.Daemon()
ns = Pyro4.locateNS()

# ✅ Create and register an INSTANCE
greeting_instance = Greeting()
greeting_uri = daemon.register(greeting_instance)
ns.register("example.greeting", greeting_uri)

print("Server is ready...")

# Start the server's request loop
daemon.requestLoop()
