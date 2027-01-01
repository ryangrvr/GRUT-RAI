"""Are all files still those of the release? Compares every file with its fingerprint in MANIFEST.json.   python tools/fingerprints.py
Run it before whole.py: that program writes its results anew, and their last digits depend on the machine."""
import hashlib,json,os,sys
here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));files=json.load(open(os.path.join(here,'MANIFEST.json')))['files']
bad=[f for f,x in files.items() if not os.path.exists(os.path.join(here,f)) or hashlib.sha256(open(os.path.join(here,f),'rb').read()).hexdigest()!=x]
print('%d of %d files are as in the release'%(len(files)-len(bad),len(files)))
for f in bad:print('   changed or missing:',f)
sys.exit(bool(bad))
