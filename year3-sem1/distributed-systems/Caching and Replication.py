import os
import shutil

# List of simulated file server directories
servers = ['server1/', 'server2/']

def replicate_file(filename, content):
    """
    Replicates a file to all simulated servers.
    """
    for server in servers:
        os.makedirs(server, exist_ok=True)  # Create the server folder if it doesn't exist
        with open(os.path.join(server, filename), 'w') as f:
            f.write(content)  # Write content to the server file

def read_file(filename):
    """
    Reads a file from cache if available; otherwise, fetches from a server and caches it.
    """
    cache_path = os.path.join('cache', filename)

    # If file exists in local cache, read and return it
    if os.path.exists(cache_path):
        print("Reading from cache")
        with open(cache_path, 'r') as f:
            return f.read()

    # If not in cache, check servers
    for server in servers:
        path = os.path.join(server, filename)
        if os.path.exists(path):
            print(f"Reading from {server}")
            os.makedirs('cache', exist_ok=True)  # Ensure cache folder exists
            shutil.copy(path, cache_path)  # Cache the file
            with open(path, 'r') as f:
                return f.read()

    return "File not found."

# ---------- Example Usage ----------
replicate_file('notes.txt', 'Distributed Systems Notes')

# First read will fetch from server and cache it
print(read_file('notes.txt'))

# Second read will fetch from local cache
print(read_file('notes.txt'))
