from multiprocessing.connection import Listener
import subprocess,sys
with Listener(r'\\.\pipe\SesameSound1485',family='AF_PIPE') as l:
 for i in range(2):
  with l.accept() as c:
   data=c.recv_bytes(65536)
   subprocess.run([sys.executable,'-I','C:/Users/DELL/.codex/plugins/cache/openai-curated-remote/audiogen/1.0.25/skills/generate-audio/scripts/save_track.py'],input=data,cwd='.teaser')
