import ESL
import socketserver  # Modern replacement for SocketServer
import logging
from websockets.sync.client import connect
import json
import fnmatch
import asyncio
import base64
from pydub import AudioSegment
from pydub.utils import make_chunks
from queue import Queue


# con = ESL.ESLconnection('213.171.8.152', '8021', 'JambonzR0ck$')

logging.basicConfig(level=logging.INFO)
log = logging.getLogger('ESL')
log.info('yes')

queue = Queue()

class ESLRequestHandler(socketserver.BaseRequestHandler):
    def setup(self):
        log.info(f"{self.client_address} connected!")
        fd = self.request.fileno()
        log.info(f"File descriptor: {fd}")

        con = ESL.ESLconnection(fd)
        log.info(f"Connected: {con.connected()}")
        if con.connected():
            info = con.getInfo()
            uuid = info.getHeader("unique-id")
            log.info(f"UUID: {uuid}")
            con.execute("answer", "", uuid)
            
            # Introduce a delay of 2 seconds (2000 milliseconds)
            # con.execute("sleep", "2000", uuid)
            metadate = {
                "callId": info.getHeader("variable_sip_call_id"),
                "to": info.getHeader("variable_sip_to_uri"),
                "from": info.getHeader("variable_sip_from_uri"),
            }
            log.info(f"Metadata: {metadate}")
            
            # receive audio
            command = f"uuid_audio_fork {uuid} start http://localhost:8765 mono 16k {json.dumps(metadate)}"
            response = con.api(command)
            # con.execute("sleep", "5000", uuid)
            log.info(f"Audio fork command response: {response.getBody()}")
            
            # send audio stream
            sample_width = 2
            
            # events = set()
            # while True:
            #     event = con.recvEvent()
            #     event.add(event.getHeader('Event-Name'))
            with connect('ws://localhost:5600') as websocket:
                while True:
                    # event = con.recvEvent()
                    try:
                        
                        message = websocket.recv()
                        log.info(f"Received message from WebSocket: {len(message)} {type(message)}")
                        audio_content = {
                            "type": "playAudio",
                            "data": {
                                "audioContentType": "raw",
                                "sampleRate": 16000,
                                "audioContent": message,
                                # "textContent": "Hi there!  How can we help?"
                                
                            }
                        }
                        # command = f"uuid_audio_fork {uuid} send_text {json.dumps(audio_content)}"
                        response = con.execute(
                            'uuid_audio_fork',
                            uuid,
                            'send_text',
                            json.dumps(audio_content)
                        )
                        log.info(f"Audio fork command response: {response.getBody()}")
                    except Exception as e:
                        log.error(f"WebSocket error: {e}")
                        break
            log.info('END')
            

# Server host is a tuple ('host', port)
server = socketserver.ThreadingTCPServer(('', 8040), ESLRequestHandler)
server.serve_forever()

# async def handle_audio(websocket):
#     log.info("WebSocket connection established")
#     async for message in websocket:
#       log.info(f"Received message: {message}")
#       queue.put(message)

# async def main():
#     server_as = await websockets.serve(handle_audio, "0.0.0.0", 5600)
#     log.info("WebSocket server started on ws://localhost:5600")
#     # await server.wait_closed()
#     server.serve_forever()
    
# asyncio.run(main())

# не удалять
# if con.connected():
#     log.info('Connected to FreeSWITCH')
#     con.events('plain', 'all')
#     while True:
#         event = con.recvEvent()
#         print(event.__dir__())
#         if event:
#             event_type = event.getHeader('Event-Name')
#             if event_type == 'CHANNEL_CREATE':
#                 caller_id = event.getHeader('Caller-Caller-ID-Number')
#                 destination = event.getHeader('Caller-Destination-Number')
#                 uuid = event.getHeader('Channel-Call-UUID')
                
#                 log.info(f"Incoming call from {caller_id} to {destination}, UUID: {uuid}")
                
#                 # Answer the call
#                 con.execute("answer", "", uuid)
                
#                 # Start audio fork
#                 command = f"uuid_audio_fork {uuid} start wss://127.0.0.0:8765 mono 16k " + "{}"
#                 response = con.api(command)
#                 log.info(f"Audio fork command response: {response}")
#                 log.info(f"Audio fork command response: {response.getBody()}")
# else:
#     print("Не удалось подключиться к Freeswitch")