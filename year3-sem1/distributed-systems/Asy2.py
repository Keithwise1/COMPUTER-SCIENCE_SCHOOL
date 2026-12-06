import Pyro4

try:
    # Connect to name server
    ns = Pyro4.locateNS()
    greeting_uri = ns.lookup("example.greeting")
    print("Greeting URI:", greeting_uri)

    # Connect to remote object
    greeting = Pyro4.Proxy(greeting_uri)

    # Call the method asynchronously
    async_result = greeting._pyroAsync().say_hello("Alice")
    print("Request sent... waiting while server processes...")

    # Wait for result (blocking)
    result = async_result.value
    print("Received:", result)

except Exception as e:
    print("❌ Error:", e)
