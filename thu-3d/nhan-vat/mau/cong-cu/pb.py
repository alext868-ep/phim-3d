import hashlib
def rv(b,i):
    r=s=0
    while 1:
        c=b[i]; i+=1; r|=(c&127)<<s; s+=7
        if c<128: return r,i
        if s>63: raise ValueError
def parse(b):
    o=[];i=0
    while i<len(b):
        k,i=rv(b,i); f,w=k>>3,k&7
        if f==0 or f>100000: raise ValueError
        if w==0: v,i=rv(b,i)
        elif w==1: v=b[i:i+8]; i+=8
        elif w==5: v=b[i:i+4]; i+=4
        elif w==2:
            n,i=rv(b,i); v=b[i:i+n]; i+=n
            if len(v)!=n: raise ValueError
        else: raise ValueError
        if i>len(b): raise ValueError
        o.append([f,w,v])
    return o
def wv(n):
    o=b''
    while 1:
        c=n&127; n>>=7
        if n: o+=bytes([c|128])
        else: return o+bytes([c])
def ser(o):
    r=[]
    for f,w,v in o:
        r.append(wv(f<<3|w))
        r.append(wv(v) if w==0 else (wv(len(v))+v if w==2 else v))
    return b''.join(r)
