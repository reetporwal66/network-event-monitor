import socket
from collections import defaultdict

HOST = "127.0.0.1"
PORT = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print("📡 Monitoring Server Running...\n")

event_count = defaultdict(int)

while True:
    data, addr = server.recvfrom(1024)
    message = data.decode()

    try:
        node, event, value, timestamp = message.split("|")
    except:
        print("Invalid message received")
        continue

    # Event Classification
    if event == "CPU_HIGH":
        level = "⚠ WARNING"
    elif event == "NODE_DOWN":
        level = "🔥 CRITICAL"
    elif event == "LOW_LOAD":
        level = "ℹ INFO"
    else:
        level = "UNKNOWN"

    event_count[event] += 1

    print(f"{level} | {node} -> {event} ({value}%) at {timestamp}")

    # Aggregated Summary
    print("\n📊 Aggregated Summary:")
    for k, v in event_count.items():
        print(f"{k}: {v}")

    print("\n" + "-"*50 + "\n")