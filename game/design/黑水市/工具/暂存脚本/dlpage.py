import json,subprocess,base64,os,shutil,hashlib
R='/home/user/machine_vision-test/'; O='/tmp/claude-0/s/546979038065/scratchpad/dlpage/'; D=R+'game/web/dist/site/'
fs=[f for f in subprocess.run(['git','ls-files','-z','game'],cwd=R,capture_output=True,text=True).stdout.split('\0') if f and not f.endswith('hollin-bay.zip')]
packs={}
for i in range(1,5):
    for k,v in json.load(open(D+f'pack{i}.json')).items(): packs[k]=hashlib.md5(base64.b64decode(v)).digest()
text,ref,b64={}, {}, {}
for f in fs:
    b=open(R+f,'rb').read(); n=os.path.basename(f)
    if packs.get(n)==hashlib.md5(b).digest(): ref[f]=n; continue
    try: text[f]=b.decode()
    except UnicodeDecodeError: b64[f]=base64.b64encode(b).decode()
for f in text: assert text[f].encode()==open(R+f,'rb').read()
json.dump({'text':text,'packed':ref,'binary':b64},open(O+'source.json','w'),ensure_ascii=False,indent=0)
for n in ['pack1.json','pack2.json','pack3.json','pack4.json','single.txt']: shutil.copy(D+n,O+n)
print(len(fs),len(text),len(ref),{k:len(v) for k,v in b64.items()}, set(packs)-set(ref.values()))
print('source zip MB',sum(os.path.getsize(R+f) for f in fs)/1e6,'packs',sum(os.path.getsize(O+f'pack{i}.json') for i in range(1,5)))
