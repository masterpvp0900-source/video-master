# python jumps.py <video> [fps] : frames that change far more than their neighbours (pops, flashes, bad joins)
import re,sys,subprocess
fps=float(sys.argv[2]) if len(sys.argv)>2 else 60
o=subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i',sys.argv[1],'-vf','scale=480:-1,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-','-f','null','-'],capture_output=True,text=True).stdout
v=[float(x) for x in re.findall(r'YAVG=([\d.e+-]+)',o)]; print(len(v),'frames')
for i in range(2,len(v)-3):
    n=max(v[max(0,i-3):i]+v[i+1:i+4])
    if v[i]>1.2 and v[i]>1.7*n: print('jump at frame',i,'%.3f s'%(i/fps),round(v[i],1),'vs',round(n,1))
