from rig import *
import time
KA=dict(haar=[hx(c) for c in("16163a","24306e","3a56a4","6a90d8","a8d0f8")],haut=[hx(c) for c in("8c4434","cc7c54","f0ac7c","fcd0a4","ffe8c8")],tuch=ramp5("801c34","d03444","ff7c68"),kleid=ramp5("1c3c74","2c68ac","5ca4dc"),hose=ramp5("342c4c","5c5480"),stiefel=ramp5("4c2c24","804c30","b87848"),gurt=ramp5("4c2814","885028","c48c50"),gold=ramp5("9c6018","e0a830","ffe070"),iris="3c78d0",hemd=ramp5("a8a0b0","e0dce4","ffffff"))
KA["ruest"]=ramp5("343c58","6c7894","b0bcd4");KA["busch"]=ramp5("78202c","b03844","f07868");KA["umhang"]=ramp5("1c5c50","50b098","b0f0d8")
R=dict(KA,haar=ramp5("5c5870","8c88a0","bcbccc","f0f0f8"),kleid=ramp5("384454","607488","98b0bc"),tuch=ramp5("2c5434","50904c","90c470"))
LI=dict(KA,haar=ramp5("701828","b03038","e8584c","ffac80"),kleid=ramp5("8c3c6c","cc6498","f8a4c4"),tuch=ramp5("c8ac78","f4e0b0","fffcec"),iris="4c9450")
FF=[Fig(KA,riemen=1),Fig(KA,umhang=1),Fig(R,frisur="glatt",bart="voll",riemen=1),Fig(LI,"kleid","lang",schuerze=1,puff=1,hemdarm=1,ende=0,wimpern=1,sw=3.4,ww=2.5),Fig(dict(KA,iris="ff5040"),"ruestung","helm",schal=0),Fig(dict(KA,haar=ramp5("28104c","5028a0","8450d8","c49cff"),kleid=ramp5("28104c","5830a4","9464dc"),iris="60f0ff"),"robe","kapuze",schal=0)]
if __name__=="__main__":
    t=time.time();fs=[0,2,3,4,10,12,14,15,16,17,18,22,25];O=[]
    for i,F in enumerate(FF):
        if i<2: rs=(0,1,2)
        else: rs=(0,1,2)
        O.append(np.concatenate([np.concatenate([F.bild(ri,f) for f in ([0,2,4,6,8] if i>1 else fs[:13])],1) for ri in rs],0 if i<2 else 1))
    print(time.time()-t);w=max(o.shape[1] for o in O);C=Image.new("RGBA",(w*2,sum(o.shape[0] for o in O)*2),(120,160,100,255));y=0
    for o in O: im=Image.fromarray(o);im=im.resize((im.width*2,im.height*2),0);C.alpha_composite(im,(0,y));y+=im.height
    C.save("/tmp/rig.png");print(C.size)
