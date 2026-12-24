# generic protobuf walk: find the canonical face mesh (vertex_buffer floats, index_buffer ints)
import sys,struct
d=open(sys.argv[1],'rb').read()
def var(b,i):
    r=s=0
    while True:
        c=b[i]; i+=1; r|=(c&127)<<s; s+=7
        if c<128: return r,i
def walk(b,p=''):
    i=0; cnt={}
    while i<len(b):
        k,i=var(b,i); f,w=k>>3,k&7
        if w==0: v,i=var(b,i)
        elif w==5: v=struct.unpack('<f',b[i:i+4])[0]; i+=4
        elif w==1: v=b[i:i+8]; i+=8
        else: n,i=var(b,i); v=b[i:i+n]; i+=n
        cnt.setdefault((f,w),[]).append(v)
    return cnt
c=walk(d)
for k,v in c.items(): print(k,len(v),[len(x) if isinstance(x,bytes) else x for x in v[:3]])
