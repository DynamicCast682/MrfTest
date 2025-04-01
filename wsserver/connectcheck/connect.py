import asyncio
import websockets

async def send_message(uri, message):
    async with websockets.connect(uri) as websocket:
        await websocket.send(message)
        print(f"Sent: {message}")
        # response = await websocket.recv()
        # print(f"Received: {response}")

async def main():
    # uri = "ws://213.171.8.152:8765"  # WebSocket server URI
    uri = "ws://localhost:8765"
    
    while True:
        await send_message(uri, 'asdas')

if __name__ == "__main__":
    asyncio.run(main())
