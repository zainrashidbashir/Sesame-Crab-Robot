import subprocess,sys
for i in range(2):
 with open(sys.argv[1],'r+b',buffering=0) as c:
  c.write(str(i).encode())
  data=c.read(65536)
 subprocess.run([sys.executable,'-I','C:/Users/DELL/.codex/plugins/cache/openai-curated-remote/audiogen/1.0.25/skills/generate-audio/scripts/save_track.py'],input=data,cwd='.teaser')
