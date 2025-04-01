import ESL

print('yes')
con = ESL.ESLconnection('localhost', '8021', 'JambonzR0ck$')
print(con.getInfo())

if con.connected():
    # Уникальный UUID канала
    uuid = "your_channel_uuid"
    # URL WebSocket-сервера
    ws_url = "wss://your-websocket-server"
    # Тип микса (mono, mixed, stereo)
    mix_type = "mono"
    # Частота дискретизации (8k или 16k)
    sampling_rate = "16k"
    # Метаданные
    metadata = '{"key": "value"}'

    # Команда для запуска audio_fork
    command = f"uuid_audio_fork {uuid} start {ws_url} {mix_type} {sampling_rate} {metadata}"
    response = con.api(command)
    print(response.getBody())
else:
    print("Не удалось подключиться к Freeswitch")