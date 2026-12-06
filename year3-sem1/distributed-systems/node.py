import socket
import threading
import time
import random

class Node:
    def __init__(self, node_id, port, other_nodes):
        self.node_id = node_id
        self.port = port
        self.other_nodes = other_nodes  # list of (host, port)
        self.timestamp = 0
        self.requesting_cs = False
        self.deferred_replies = []

        
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind(('localhost', self.port))
        self.server.listen()
        threading.Thread(target=self.listen_for_messages, daemon=True).start()

    def listen_for_messages(self):
        while True:
            conn, _ = self.server.accept()
            msg = conn.recv(1024).decode()
            self.handle_message(msg)
            conn.close()

    def handle_message(self, msg):
        print(f"[Node {self.node_id}] Received: {msg}")
        parts = msg.split()
        if parts[0] == "REQUEST":
            their_ts, their_id = int(parts[1]), int(parts[2])
            if (not self.requesting_cs or
                (self.timestamp, self.node_id) > (their_ts, their_id)):
                self.send_reply(int(their_id))
            else:
                self.deferred_replies.append(int(their_id))
        elif parts[0] == "REPLY":
            print(f"[Node {self.node_id}] Got REPLY from {parts[1]}")

    def send_message(self, host, port, message):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((host, port))
            time.sleep(random.uniform(0.5, 2.0))  
            s.sendall(message.encode())
            s.close()
        except Exception as e:
            print(f"[Node {self.node_id}] Failed to send to {port}: {e}")

    def send_request(self):
        self.requesting_cs = True
        self.timestamp = int(time.time())
        for host, port in self.other_nodes:
            msg = f"REQUEST {self.timestamp} {self.node_id}"
            self.send_message(host, port, msg)

    def send_reply(self, target_id):
        for host, port in self.other_nodes:
            if int(port) % 1000 == target_id:  
                msg = f"REPLY {self.node_id}"
                self.send_message(host, port, msg)

    def release_cs(self):
        print(f"[Node {self.node_id}] Exiting CS. Sending deferred replies...")
        self.requesting_cs = False
        for nid in self.deferred_replies:
            self.send_reply(nid)
        self.deferred_replies.clear()



if __name__ == "__main__":
    import sys
    node_id = int(sys.argv[1])
    port = 5000 + node_id
    other_ports = [( "localhost", p) for p in range(5001, 5003) if p != port]
    node = Node(node_id, port, other_ports)

    print(f"Node {node_id} running on port {port}")
    time.sleep(2)

    # Request CS
    node.send_request()

    # Wait before releasing CS
    time.sleep(10)
    node.release_cs()
