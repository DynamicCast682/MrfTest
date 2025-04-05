import ESL
import socketserver  # Modern replacement for SocketServer
import logging
from websockets.sync.client import connect
import json
import fnmatch
import asyncio
import base64
import threading
import time
from pydub import AudioSegment
from pydub.utils import make_chunks
from queue import Queue




logging.basicConfig(level=logging.INFO)
log = logging.getLogger('ESL')
log.info('yes')

# class ESLRequestHandler(socketserver.BaseRequestHandler):
#     def setup(self):
#         log.info(f"{self.client_address} connected!")
#         fd = self.request.fileno()
#         log.info(f"File descriptor: {fd}")

#         con = ESL.ESLconnection(fd)
#         log.info(f"Connected: {con.connected()}")
#         if con.connected():
#             info = con.getInfo()
#             uuid = info.getHeader("unique-id")
#             log.info(f"UUID: {uuid}")
#             con.execute("answer", "", uuid)
            
            
#             metadate = {
#                 "callId": info.getHeader("variable_sip_call_id"),
#                 "to": info.getHeader("variable_sip_to_uri"),
#                 "from": info.getHeader("variable_sip_from_uri"),
#             }
#             log.info(f"Metadata: {metadate}")
            
            
#             command = f"uuid_audio_fork {uuid} start http://localhost:8765 mono 16000 {json.dumps(metadate)}"
#             # true true 16000
#             response = con.api(command)
            
#             log.info(f"Audio fork command response: {response.getBody()}")
            
#             audio_file = '/audio_files/test_input.wav'
#             # cmd = "uuid_audio {} start {}\n\n".format(uuid, audio_file)
#             # con.send(cmd)
            
#             con.execute("playback", audio_file, uuid)
            
#             time.sleep(10)
#             con.disconnect()
#             # /events plain CUSTOM mod_audio_fork::play_audio
#             # /events plain CUSTOM
#             # /events plain PLAYBACK_STOP
#             log.info('END')
#             self.finish()
            
#     def plain_events(self, con):
#         con.events('plain', 'all')
#         while True:
#             event = con.recvEvent()
#             name = event.getHeader('Event-Name')
#             subclass = event.getHeader('Event-Subclass')
#             log.info(f"Event name: {name} {subclass} {type(subclass)}")
            
#             # if type(subclass) is str:
#             #     if fnmatch.fnmatch(subclass.lower(), '*audio*fork*play'):
#             #         log.info(f"Event name: {event.getBody()}")
#             #         break
#             if name == 'SERVER_DISCONNECTED':
#                 con.disconnect()
#                 break
    
#     def resend_audio(self, conn, uuid):
#         with connect('ws://localhost:5600') as websocket:
#             log.info("WebSocket connection established")
#             while True:
#                 try:
#                     message = websocket.recv()
#                     log.info(f"Received message from WebSocket: {len(message)} {type(message)}")
#                     self.send_freeswitch_event(conn, uuid, message)
#                     # mod_audio_fork.c:181 mod_audio_fork ({"type":): no bug, failed sending text: "playAudio",.
#                     # self.send_text(conn, uuid, message)
#                 except Exception as e:
#                     log.error(f"WebSocket error: {e}")
#                     break
                
#     def send_text(self, con, uuid, base64_audio):
#         body = {
#             "type": "playAudio",
#             "data": {
#                 "audioContentType": "raw",
#                 "sampleRate": 16000,
#                 "audioContent": base64_audio,
#                 "textContent": "Hi there! How can we help?"
#             }
#         }
#         command = f"uuid_audio_fork {uuid} send_text {json.dumps(body)}"
#         response = con.api(command)
#         log.info(f"Audio fork command response: {response.getBody()}")
        
#     def send_freeswitch_event(self, con, uuid, base64_audio):
#         event = ESL.ESLevent("CUSTOM", "mod_audio_fork::play_audio")
#         event.addHeader("Event-Name", "CUSTOM")
#         event.addHeader("Event-Subclass", "mod_audio_fork::play_audio")
        

#         # body = {
#         #     "audioContentType": "raw",
#         #     "sampleRate": 8000,
#         #     "textContent": "Hi there! How can we help?",
#         #     "file": "/tmp/7dd5e34e-5db4-4edb-a166-757e5d29b941_2.tmp.r8"
#         # }
#         event.addHeader("unique-id", uuid)
#         body = {
#             "type": "playAudio",
#             "data": {
#                 "audioContentType": "raw",
#                 "sampleRate": 16000,
#                 "audioContent": base64_audio,
#                 # "textContent": "Hi there! How can we help?"
#             }
#         }
#         event.addBody(json.dumps(body))
#         res = con.sendEvent(event)
        
#         log.info(f"Response: {res}")
#         # log.info(f"Sending FreeSWITCH event: {body.__str__()[:100]}")
        
            

# server = socketserver.ThreadingTCPServer(('', 8040), ESLRequestHandler)
# server.serve_forever()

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

# https://meowpad.pw/cdn/meowpad/sounds/63686d62-goida.mp3
# не удалять
con = ESL.ESLconnection('213.171.8.152', '8021', 'JambonzR0ck$')
if con.connected():
    log.info('Connected to FreeSWITCH')
    con.events('plain', 'all')
    while True:
        event = con.recvEvent()
        if event:
            event_type = event.getHeader('Event-Name')
            if event_type == 'CHANNEL_CREATE':
                log.info('CREATE CAHHNEL')
                caller_id = event.getHeader('Caller-Caller-ID-Number')
                destination = event.getHeader('Caller-Destination-Number')
                uuid = event.getHeader('Channel-Call-UUID')
                
                audio_file = '/audio_files/test_input.wav'
                con.execute("answer", "", uuid)
                res = con.execute("playback", "http://localhost:2584/test_input.wav", uuid)
                # event.
                log.info(f"Playback response: {res}")
                # log.info(f"Incoming call from {caller_id} to {destination}, UUID: {uuid}")
                
                # # Answer the call
                # con.execute("answer", "", uuid)
                
                # # Start audio fork
                # command = f"uuid_audio_fork {uuid} start wss://127.0.0.0:8765 mono 16k " + "{}"
                # response = con.api(command)
                # log.info(f"Audio fork command response: {response}")
                # log.info(f"Audio fork command response: {response.getBody()}")
else:
    print("Не удалось подключиться к Freeswitch")