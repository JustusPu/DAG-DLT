import asyncio
import socket
import time

IP=socket.gethostbyname(socket.gethostname())
BROADCAST_IP='.'.join(IP.split('.')[:-1]+["255"])
BROADCAST_PORT = 50000
MESSAGE = b"Hallo"
INTERVAL = 5


class BroadcastListener(asyncio.DatagramProtocol):
    def datagram_received(self, data, addr):
        print(f"[{time.strftime('%H:%M:%S')}] Empfangene Nachricht von {addr}: {data.decode()}",flush=True)


async def broadcast_task():
    loop = asyncio.get_running_loop()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    sock.setblocking(False)

    while True:
        sock.sendto(MESSAGE, (BROADCAST_IP, BROADCAST_PORT))
        print(f"[{time.strftime('%H:%M:%S')}] Broadcast gesendet: {MESSAGE.decode()}",flush=True)
        await asyncio.sleep(INTERVAL)


async def main():
    loop = asyncio.get_running_loop()

    # Listener
    await loop.create_datagram_endpoint(
        lambda: BroadcastListener(),
        local_addr=(BROADCAST_IP, BROADCAST_PORT),
        allow_broadcast=True
    )

    # Broadcaster
    await broadcast_task()


if __name__ == "__main__":
    asyncio.run(main())
