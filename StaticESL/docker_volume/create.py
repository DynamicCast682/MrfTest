

for file in ['copy/modules.conf', 'copy/modules.conf.in']:
  filename = 'docker_volume/' + file
  with open(filename, 'r') as f:
    data = f.read()
  data = data.replace('applications/mod_av', '#applications/mod_av')
  data = data.replace('applications/mod_signalwire', '#applications/mod_signalwire')
  data = data.replace('#applications/mod_soundtouch', 'applications/mod_soundtouch')
  with open(filename, 'w') as f:
    f.write(data)