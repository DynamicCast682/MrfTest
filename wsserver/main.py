import asyncio
import websockets
import logging
import pickle

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

data = []
async def handle_audio(websocket):
    log.info("WebSocket connection established")
    async for message in websocket:
      log.info(f"Received message: {message}")
    #   if len(data) > 2000:
    #       with open("received_audio.dat", "wb") as audio_file:
    #           pickle.dump(data, audio_file)
    #           log.info("Saved data to received_audio.dat")
      
    # with open("received_audio.raw", "wb") as audio_file:
    #     try:
    #         async for message in websocket:
    #             if isinstance(message, bytes):
    #                 audio_file.write(message)
    #                 print("Received audio chunk")
    #             else:
    #                 print("Non-binary message received, ignoring")
    #     except websockets.ConnectionClosed:
    #         print("WebSocket connection closed")

async def main():
    server = await websockets.serve(handle_audio, "0.0.0.0", 8765)
    log.info("WebSocket server started on ws://localhost:8765")
    await server.wait_closed()

if __name__ == "__main__":
    asyncio.run(main())
