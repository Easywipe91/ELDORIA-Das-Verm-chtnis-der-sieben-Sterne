from probe import *
import sys
def zoom(L,k=6,cols=8,out="/tmp/zoom.png"):
    b=[Image.fromarray(F.bild(ri,f)).resize((64*k,64*k),0) for F,ri,f in L];C=Image.new("RGBA",(cols*64*k,((len(b)-1)//cols+1)*64*k),(120,160,100,255))
    for i,q in enumerate(b): C.alpha_composite(q,(i%cols*64*k,i//cols*64*k))
    C.save(out)
if __name__=="__main__": zoom([(FF[0],0,f) for f in(0,1,2,3,4,6)]+[(FF[0],1,3),(FF[0],2,1),(FF[0],2,3),(FF[0],2,0),(FF[2],0,0),(FF[2],2,0),(FF[3],0,3),(FF[3],2,3),(FF[4],2,3),(FF[5],2,3)],k=4,cols=8)
