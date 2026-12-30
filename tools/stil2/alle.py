from figuren import *
def tafel(N,out,cols=8,z=2):
    C=Image.new("RGBA",(cols*2*64*z,((len(N)-1)//cols+1)*64*z),(120,160,100,255))
    for i,n in enumerate(N):
        a=Image.open(AUS+n+".png")
        for j,(r,c) in enumerate(((0,0),(2,1))): C.alpha_composite(a.crop((c*64,r*64,c*64+64,r*64+64)).resize((64*z,64*z),0),((i%cols*2+j)*64*z,i//cols*64*z))
    C.save(out)
if __name__=="__main__": tafel(list(SCHNITT)+["kael","kael_leather","kael_frostcoat","kael_firerobe_cape","kael_star_robe","kael_tide_cape"],"/tmp/alle.png")
