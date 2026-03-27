import socket
import time
import random
from datetime import datetime

HOST = "127.0.0.1"
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Unique Node ID
node_id = f"NODE{random.randint(1, 100)}"

print(f"🚀 {node_id} started...\n")

while True:
    cpu = random.randint(10, 100)

    event = None

    # Event Detection (Edge Filtering)
    if cpu > 80:
        event = "CPU_HIGH"
    elif cpu < 20:
        event = "LOW_LOAD"
    elif random.random() < 0.05:   # simulate failure randomly
        event = "NODE_DOWN"

    if event:
        timestamp = datetime.now().strftime("%H:%M:%S")
        message = f"{node_id}|{event}|{cpu}|{timestamp}"

        # Packet loss tolerance (send twice)
        client.sendto(message.encode(), (HOST, PORT))
        client.sendto(message.encode(), (HOST, PORT))

        print(f"📤 Sent: {message}")

    time.sleep(2)