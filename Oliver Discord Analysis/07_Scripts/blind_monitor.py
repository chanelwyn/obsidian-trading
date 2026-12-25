"""Log every open of a file below the watched folders (Linux inotify, standard library only)."""
import ctypes, ctypes.util, os, struct, sys, time, select
libc=ctypes.CDLL(ctypes.util.find_library('c'),use_errno=True)
IN_OPEN=0x20; IN_ISDIR=0x40000000; IN_CREATE=0x100; IN_Q_OVERFLOW=0x4000
def main(log,stop,skip,roots):
    fd=libc.inotify_init1(0o4000)
    if fd<0: sys.exit('inotify not available')
    wd={}
    def add(p):
        w=libc.inotify_add_watch(fd,os.fsencode(p),IN_OPEN|IN_CREATE)
        if w<0: print('cannot watch',p,os.strerror(ctypes.get_errno()),file=sys.stderr)
        else: wd[w]=p
    for r in roots:
        for d,ds,_ in os.walk(r):
            ds[:]=[x for x in ds if os.path.join(d,x) not in skip and x!='.git']
            add(d)
    f=open(log,'a',buffering=1, newline="\n"); f.write(f"# start {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())} watching {len(wd)} folders\n")
    while not os.path.exists(stop):
        r,_,_=select.select([fd],[],[],0.5)
        if not r: continue
        try: b=os.read(fd,1<<16)
        except BlockingIOError: continue
        i=0
        while i<len(b):
            w,m,c,n=struct.unpack_from('iIII',b,i); name=b[i+16:i+16+n].split(b'\0')[0].decode('utf-8','replace'); i+=16+n
            if m&IN_Q_OVERFLOW: f.write('# QUEUE OVERFLOW\n'); continue
            p=os.path.join(wd.get(w,'?'),name)
            if m&IN_CREATE and m&IN_ISDIR: add(p); continue
            if m&IN_OPEN and not m&IN_ISDIR: f.write(f"{time.strftime('%H:%M:%S',time.gmtime())}\t{p}\n")
    f.write(f"# stop {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}\n")
if __name__=='__main__':
    log,stop,skip=sys.argv[1:4]; main(log,stop,set(skip.split(':')),sys.argv[4:])
