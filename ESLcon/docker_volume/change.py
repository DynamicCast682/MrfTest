import sys

# if sys.argv[1] == 'release':
#   ...
print('start')
print(sys.argv)

for filename in ['modules.conf',
                 'build/modules.conf.in',
                 'configure.ac'
                 ]:
  with open(filename, 'r') as f:
    content = f.read()
  
  
  if sys.argv[1] == 'release':
    if filename != 'configure.ac':
      if content.count('#asr_tts/mod_flite') != 1:
        raise Exception('asr_tts/mod_flite')
      if content.count('applications/mod_av') - content.count('applications/mod_avmd') != 1:
        raise Exception('applications/mod_av')
      if content.count('applications/mod_signalwire') != 1:
        raise Exception('applications/mod_signalwire')
      if content.count('#applications/mod_soundtouch') != 1:
        raise Exception('applications/mod_soundtouch')
      
      content = content.replace('#asr_tts/mod_flite', 'asr_tts/mod_audio_fork')
      # #languages/mod_python3
      content = content.replace('#languages/mod_python3', 'languages/mod_python3')
      content = content.replace('applications/mod_av', '#applications/mod_av')
      content = content.replace('applications/mod_av', '#applications/mod_av')
      content = content.replace('applications/mod_signalwire', '#applications/mod_signalwire')
      content = content.replace('#applications/mod_soundtouch', 'applications/mod_soundtouch')
    else:
      if content.count('src/mod/asr_tts/mod_flite/Makefile') != 1:
        raise Exception('src/mod/asr_tts/mod_flite/Makefile')
      res = []
      d = content.split('\n')
      for dd in d:
        if 'src/mod/asr_tts/mod_flite/Makefile' in dd:
          res.append(dd)
          res.append(dd.replace('src/mod/asr_tts/mod_flite/Makefile', 'src/mod/asr_tts/mod_audio_fork/Makefile'))
        else:
          res.append(dd)
      content = '\n'.join(res)
    
    
  
  with open(filename, 'w') as f:
    f.write(content)

import time 
# time.sleep(5)