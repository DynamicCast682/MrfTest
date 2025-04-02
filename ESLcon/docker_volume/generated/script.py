import ESL
import socketserver  # Modern replacement for SocketServer
import logging
import json
import fnmatch
import base64
from pydub import AudioSegment
from pydub.utils import make_chunks


# con = ESL.ESLconnection('213.171.8.152', '8021', 'JambonzR0ck$')

logging.basicConfig(level=logging.DEBUG)
log = logging.getLogger('ESL')
log.info('yes')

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
            con.execute("sleep", "2000", uuid)
            metadate = {
                "callId": info.getHeader("variable_sip_call_id"),
                "to": info.getHeader("variable_sip_to_uri"),
                "from": info.getHeader("variable_sip_from_uri"),
            }
            log.info(f"Metadata: {metadate}")
            
            # receive audio
            command = f"uuid_audio_fork {uuid} start http://localhost:8765 mono 16k {json.dumps(metadate)}"
            response = con.api(command)
            con.execute("sleep", "5000", uuid)
            log.info(f"Audio fork command response: {response.getBody()}")
            
            # send audio stream
            sample_width = 2
            while True:
                event = con.recvEvent()
                if event:
                    event_name = event.getHeader("Event-Name")
                    # log.info(f"Received event: {event_name}")
                    
                    # Завершите звонок, если канал закрыт
                    if fnmatch.fnmatch(event_name.lower(), "*audio*"):
                        log.info(f"Audio event detected: {event_name}")
                        audio_data = event.getBody()
                        log.info(f"Audio data: {audio_data}")
                    if event_name == "CHANNEL_HANGUP":
                        log.info("Channel hangup detected. Stopping audio fork.")
                        con.api(f"uuid_audio_fork {uuid} stop")
                        break
            
            # while True:
                
            # audio = AudioSegment.from_file('test_input.raw',
            #                                format="raw", 
            #                                frame_rate=16000, 
            #                                channels=1, 
            #                                sample_width=sample_width)
            # audio_data = {
            #     "type": "playAudio",
            #     "data": {
            #         "audioContentType": "raw",
            #         "sampleRate": 16000,
            #         "audioContent": base64.b64encode(audio.raw_data).decode('utf-8'),
            #         "textContent": "Playing audio file"
            #     }
            # }
            # audio_json = json.dumps(audio_data)
            # log.info(f"Audio JSON: {audio_json}")
            # command = f"uuid_audio_fork {uuid} send_text {audio_json}"
            # response = con.api(command)
            # log.info(f"send_text response: {response.getBody()}")
        
            # chunks = make_chunks(audio, chunk_size)
            # for chunk in chunks:
            #     base64_audio = base64.b64encode(chunk.raw_data).decode('utf-8')
            #     audio_data = {
            #         "type": "playAudio",
            #         "data": {
            #             "audioContentType": "raw",
            #             "sampleRate": 16000,
            #             "audioContent": base64_audio,
            #             "textContent": "Playing audio file"
            #         }
            #     }
            #     audio_json = json.dumps(audio_data)
            #     log.info(f"Audio JSON: {audio_json}")
            #     command = f"uuid_audio_fork {uuid} send_text {audio_json}"
            #     response = con.api(command)
            #     log.info(f"send_text response: {response.getBody()}")
            
            log.info('END')
            

# Server host is a tuple ('host', port)
server = socketserver.ThreadingTCPServer(('', 8040), ESLRequestHandler)
server.serve_forever()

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