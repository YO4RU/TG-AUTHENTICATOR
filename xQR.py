import argparse;import base64;import binascii;import bisect;import functools;import hashlib;import html;import io;import itertools;import math;import numpy;import json;import logging;import os;import pyotp;import re;import secrets;import shutil;import sys;import telebot;import tempfile;import threading;import time;from collections import defaultdict,deque;from contextlib import contextmanager;from cryptography.fernet import Fernet,InvalidToken;from datetime import datetime,timezone;from functools import wraps;from pathlib import Path;from PIL import Image,ImageOps;from telebot import types;from telebot.apihelper import ApiTelegramException;from urllib.parse import parse_qs,unquote,urlparse
xMb=5*1024*1024;xMp=40_000_000;xAn="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"
xEb=(((7,1),(10,1),(15,1),(20,1),(26,1),(18,2),(20,2),(24,2),(30,2),(18,4),(20,4),(24,4),(26,4),(30,4),(22,6),(24,6),(28,6),(30,6),(28,7),(28,8),(28,8),(28,9),(30,9),(30,10),(26,12),(28,12),(30,12),(30,13),(30,14),(30,15),(30,16),(30,17),(30,18),(30,19),(30,19),(30,20),(30,21),(30,22),(30,24),(30,25)),((10,1),(16,1),(26,1),(18,2),(24,2),(16,4),(18,4),(22,4),(22,5),(26,5),(30,5),(22,8),(22,9),(24,9),(24,10),(28,10),(28,11),(26,13),(26,14),(26,16),(26,17),(28,17),(28,18),(28,20),(28,21),(28,23),(28,25),(28,26),(28,28),(28,29),(28,31),(28,33),(28,35),(28,37),(28,38),(28,40),(28,43),(28,45),(28,47),(28,49)),((13,1),(22,1),(18,2),(26,2),(18,4),(24,4),(18,6),(22,6),(20,8),(24,8),(28,8),(26,10),(24,12),(20,16),(30,12),(24,17),(28,16),(28,18),(26,21),(30,20),(28,23),(30,23),(30,25),(30,27),(30,29),(28,34),(30,34),(30,35),(30,38),(30,40),(30,43),(30,45),(30,48),(30,51),(30,53),(30,56),(30,59),(30,62),(30,65),(30,68)),((17,1),(28,1),(22,2),(16,4),(22,4),(28,4),(26,5),(26,6),(24,8),(28,8),(24,11),(28,11),(22,16),(24,16),(24,18),(30,16),(28,19),(28,21),(26,25),(28,25),(30,25),(24,34),(30,30),(30,32),(30,35),(30,37),(30,40),(30,42),(30,45),(30,48),(30,51),(30,54),(30,57),(30,60),(30,63),(30,66),(30,70),(30,74),(30,77),(30,81)))
class QrErRoR(Exception):pass
def BuIlDGf():
    eXp,lOg,vAlUe=[0]*512,[0]*256,1
    for i in range(255):
        eXp[i]=vAlUe;lOg[vAlUe]=i;vAlUe<<=1
        if vAlUe&0x100:vAlUe^=0x11D
    for i in range(255,512):eXp[i]=eXp[i-255]
    return eXp,lOg
xGe,xGl=BuIlDGf()
def GfMuL(a,b):return xGe[xGl[a]+xGl[b]] if a and b else 0
def GfDiV(a,b):return xGe[xGl[a]-xGl[b]+255] if a else 0
def RsSyNdRoMeS(bLoCk,cOuNt):
    rEsUlT=[]
    for i in range(cOuNt):
        vAlUe,x=0,xGe[i]
        for cOeFfIcIeNt in bLoCk:vAlUe=GfMuL(vAlUe,x)^cOeFfIcIeNt
        rEsUlT.append(vAlUe)
    return rEsUlT
def PoLyEvAl(pOlY,x):
    vAlUe,pOwEr=0,1
    for cOeFfIcIeNt in pOlY:vAlUe^=GfMuL(cOeFfIcIeNt,pOwEr);pOwEr=GfMuL(pOwEr,x)
    return vAlUe
def RsCoRrEcT(bLoCk,cOuNt):
    sYnDrOmEs=RsSyNdRoMeS(bLoCk,cOuNt)
    if not any(sYnDrOmEs):return list(bLoCk)
    lOcAtOr,pReViOuS,lEnGtH,sHiFt,lAsT=[1],[1],0,1,1
    for n in range(cOuNt):
        dElTa=sYnDrOmEs[n]
        for i in range(1,min(lEnGtH,len(lOcAtOr)-1)+1):dElTa^=GfMuL(lOcAtOr[i],sYnDrOmEs[n-i])
        if dElTa==0:sHiFt+=1;continue
        fAcToR=GfDiV(dElTa,lAsT);uPdAtE=[0]*sHiFt+[GfMuL(c,fAcToR) for c in pReViOuS];oLd=lOcAtOr;sIzE=max(len(lOcAtOr),len(uPdAtE));lOcAtOr=[(lOcAtOr[i] if i<len(lOcAtOr) else 0)^(uPdAtE[i] if i<len(uPdAtE) else 0) for i in range(sIzE)]
        if 2*lEnGtH<=n:lEnGtH,pReViOuS,lAsT,sHiFt=n+1-lEnGtH,oLd,dElTa,1
        else:sHiFt+=1
    if lEnGtH*2>cOuNt:raise QrErRoR("Too many damaged modules.")
    sIzE=len(bLoCk);pOsItIoNs=[p for p in range(sIzE) if PoLyEvAl(lOcAtOr,xGe[(255-p)%255])==0]
    if len(pOsItIoNs)!=lEnGtH:raise QrErRoR("Damaged QR code.")
    oMeGa=[0]*cOuNt
    for i,s in enumerate(sYnDrOmEs):
        for j,c in enumerate(lOcAtOr):
            if i+j<cOuNt:oMeGa[i+j]^=GfMuL(s,c)
    cOrReCtEd=list(bLoCk)
    for p in pOsItIoNs:
        xInV=xGe[(255-p)%255];dErIvAtIvE,pOwEr=0,1
        for i in range(1,len(lOcAtOr)):
            if i%2:dErIvAtIvE^=GfMuL(lOcAtOr[i],pOwEr)
            pOwEr=GfMuL(pOwEr,xInV)
        if dErIvAtIvE==0:raise QrErRoR("Damaged QR code.")
        cOrReCtEd[sIzE-1-p]^=GfMuL(xGe[p],GfDiV(PoLyEvAl(oMeGa,xInV),dErIvAtIvE))
    if any(RsSyNdRoMeS(cOrReCtEd,cOuNt)):raise QrErRoR("Damaged QR code.")
    return cOrReCtEd
def FoRmAtBiTs(dAtA):
    vAlUe=dAtA<<10
    for sHiFt in range(4,-1,-1):
        if vAlUe&(1<<(sHiFt+10)):vAlUe^=0x537<<sHiFt
    return ((dAtA<<10)|vAlUe)^0x5412
xFt={FoRmAtBiTs(bItS<<3|mAsK):(lEvEl,mAsK) for bItS,lEvEl in ((1,0),(0,1),(3,2),(2,3)) for mAsK in range(8)}
def AlIgNmEnTCeNtErS(vErSiOn):
    if vErSiOn==1:return []
    cOuNt=vErSiOn//7+2;sIzE=17+4*vErSiOn;sTeP=26 if vErSiOn==32 else (vErSiOn*4+cOuNt*2+1)//(cOuNt*2-2)*2
    return [6]+[sIzE-7-(cOuNt-2-i)*sTeP for i in range(cOuNt-1)]
@functools.lru_cache(maxsize=None)
def FuNcTiOnMaSk(vErSiOn):
    sIzE=17+4*vErSiOn;rEsErVeD=numpy.zeros((sIzE,sIzE),dtype=bool);rEsErVeD[:9,:9]=True;rEsErVeD[:9,sIzE-8:]=True;rEsErVeD[sIzE-8:,:9]=True;rEsErVeD[6,:]=True;rEsErVeD[:,6]=True;cEnTeRs=AlIgNmEnTCeNtErS(vErSiOn)
    for r in cEnTeRs:
        for c in cEnTeRs:
            if (r<8 and c<8) or (r<8 and c>sIzE-9) or (r>sIzE-9 and c<8):continue
            rEsErVeD[r-2:r+3,c-2:c+3]=True
    if vErSiOn>=7:rEsErVeD[sIzE-11:sIzE-8,:6]=True;rEsErVeD[:6,sIzE-11:sIzE-8]=True
    return rEsErVeD
@functools.lru_cache(maxsize=None)
def ReAdOrDeR(vErSiOn):
    sIzE=17+4*vErSiOn;rEsErVeD=FuNcTiOnMaSk(vErSiOn);oRdEr,cOlUmN,uPwArD=[],sIzE-1,True
    while cOlUmN>0:
        if cOlUmN==6:cOlUmN-=1
        for r in (range(sIzE-1,-1,-1) if uPwArD else range(sIzE)):
            for c in (cOlUmN,cOlUmN-1):
                if not rEsErVeD[r,c]:oRdEr.append((r,c))
        uPwArD=not uPwArD;cOlUmN-=2
    return numpy.array(oRdEr)
def MaSkPaTtErN(mAsK,r,c):return (r+c)%2==0 if mAsK==0 else r%2==0 if mAsK==1 else c%3==0 if mAsK==2 else (r+c)%3==0 if mAsK==3 else (r//2+c//3)%2==0 if mAsK==4 else (r*c)%2+(r*c)%3==0 if mAsK==5 else ((r*c)%2+(r*c)%3)%2==0 if mAsK==6 else ((r+c)%2+(r*c)%3)%2==0
def ReAdFoRmAt(mAtRiX):
    sIzE=mAtRiX.shape[0]
    def BiT(x,y):return int(mAtRiX[y,x])
    fIrSt=0
    for x in range(6):fIrSt=fIrSt<<1|BiT(x,8)
    for x,y in ((7,8),(8,8),(8,7)):fIrSt=fIrSt<<1|BiT(x,y)
    for y in range(5,-1,-1):fIrSt=fIrSt<<1|BiT(8,y)
    sEcOnD=0
    for y in range(sIzE-1,sIzE-8,-1):sEcOnD=sEcOnD<<1|BiT(8,y)
    for x in range(sIzE-8,sIzE):sEcOnD=sEcOnD<<1|BiT(x,8)
    bEsT=None
    for cOdE,iNfO in xFt.items():
        dIsTaNcE=min(bin(cOdE^fIrSt).count("1"),bin(cOdE^sEcOnD).count("1"))
        if bEsT is None or dIsTaNcE<bEsT[0]:bEsT=(dIsTaNcE,iNfO)
    if bEsT[0]>3:raise QrErRoR("Unreadable QR format.")
    return bEsT[1]
def RaWCoDeWoRdS(mAtRiX,vErSiOn,mAsK):
    sIzE=mAtRiX.shape[0];rOwS,cOlUmNs=numpy.indices((sIzE,sIzE));dAtA=mAtRiX^MaSkPaTtErN(mAsK,rOwS,cOlUmNs);oRdEr=ReAdOrDeR(vErSiOn);bItS=dAtA[oRdEr[:,0],oRdEr[:,1]].astype(numpy.uint8)
    return list(numpy.packbits(bItS[:len(bItS)//8*8]))
def SpLiTSiZeS(tOtAl,cOuNt,pArItY):sHoRt,lOnGeR=divmod(tOtAl-pArItY*cOuNt,cOuNt);return [sHoRt]*(cOuNt-lOnGeR)+[sHoRt+1]*lOnGeR
def DeInTeRlEaVe(cOdEwOrDs,sIzEs,pArItY):
    bLoCkS=[[] for _ in sIzEs];iNdEx=0
    for i in range(max(sIzEs)):
        for b,sIzE in enumerate(sIzEs):
            if i<sIzE:bLoCkS[b].append(int(cOdEwOrDs[iNdEx]));iNdEx+=1
    for _ in range(pArItY):
        for bLoCk in bLoCkS:bLoCk.append(int(cOdEwOrDs[iNdEx]));iNdEx+=1
    return bLoCkS
def CoRrEcTBlOcKs(cOdEwOrDs,vErSiOn,lEvEl):
    pArItY,cOuNt=xEb[lEvEl][vErSiOn-1]
    if len(cOdEwOrDs)-pArItY*cOuNt<=0:raise QrErRoR("Unsupported QR structure.")
    sIzEs=SpLiTSiZeS(len(cOdEwOrDs),cOuNt,pArItY);rEsUlT=[]
    for sIzE,bLoCk in zip(sIzEs,DeInTeRlEaVe(cOdEwOrDs,sIzEs,pArItY)):rEsUlT+=RsCoRrEcT(bLoCk,pArItY)[:sIzE]
    return rEsUlT
def PaRsEStReAm(dAtA,vErSiOn):
    bItS="".join(f"{bYtE:08b}" for bYtE in dAtA);sTaTe={"pos":0}
    def TaKe(cOuNt):
        if sTaTe["pos"]+cOuNt>len(bItS):raise QrErRoR("Truncated QR data.")
        vAlUe=int(bItS[sTaTe["pos"]:sTaTe["pos"]+cOuNt],2);sTaTe["pos"]+=cOuNt;return vAlUe
    gRoUp=0 if vErSiOn<=9 else 1 if vErSiOn<=26 else 2;wIdThS={1:(10,12,14),2:(9,11,13),4:(8,16,16)};oUt=bytearray()
    while sTaTe["pos"]+4<=len(bItS):
        mOdE=TaKe(4)
        if mOdE==0:break
        if mOdE==7:fIrSt=TaKe(8);TaKe(0 if fIrSt<0x80 else 8 if fIrSt<0xC0 else 16);continue
        if mOdE not in wIdThS:raise QrErRoR("Unsupported QR data mode.")
        cOuNt=TaKe(wIdThS[mOdE][gRoUp])
        if mOdE==1:
            while cOuNt>0:sIzE=min(cOuNt,3);oUt+=str(TaKe({1:4,2:7,3:10}[sIzE])).zfill(sIzE).encode();cOuNt-=sIzE
        elif mOdE==2:
            while cOuNt>0:
                if cOuNt>=2:pAiR=TaKe(11);oUt+=(xAn[pAiR//45]+xAn[pAiR%45]).encode();cOuNt-=2
                else:oUt+=xAn[TaKe(6)].encode();cOuNt-=1
        else:oUt+=bytes(TaKe(8) for _ in range(cOuNt))
    try:return oUt.decode("utf-8")
    except UnicodeDecodeError:return oUt.decode("latin-1")
def DeCoDeMaTrIx(mAtRiX):vErSiOn=(mAtRiX.shape[0]-17)//4;lEvEl,mAsK=ReAdFoRmAt(mAtRiX);cOdEwOrDs=RaWCoDeWoRdS(mAtRiX,vErSiOn,mAsK);return PaRsEStReAm(CoRrEcTBlOcKs(cOdEwOrDs,vErSiOn,lEvEl),vErSiOn)
def OtSu(gRaY):
    hIsToGrAm=numpy.bincount(gRaY.ravel(),minlength=256).astype(numpy.float64);lEvElS=numpy.arange(256);wEiGhTDaRk=numpy.cumsum(hIsToGrAm);wEiGhTLiGhT=hIsToGrAm.sum()-wEiGhTDaRk;sUmDaRk=numpy.cumsum(hIsToGrAm*lEvElS)
    with numpy.errstate(divide="ignore",invalid="ignore"):mEaNDaRk=sUmDaRk/wEiGhTDaRk;mEaNLiGhT=((hIsToGrAm*lEvElS).sum()-sUmDaRk)/wEiGhTLiGhT;bEtWeEn=wEiGhTDaRk*wEiGhTLiGhT*(mEaNDaRk-mEaNLiGhT)**2
    return int(numpy.argmax(numpy.nan_to_num(bEtWeEn)))
def AdApTiVe(gRaY):
    sIzE=max(15,(min(gRaY.shape)//8)|1);pAdDeD=numpy.pad(gRaY.astype(numpy.float64),sIzE//2,mode="edge");iNtEgRaL=numpy.zeros((pAdDeD.shape[0]+1,pAdDeD.shape[1]+1));iNtEgRaL[1:,1:]=pAdDeD.cumsum(0).cumsum(1);hEiGhT,wIdTh=gRaY.shape
    wInDoW=iNtEgRaL[sIzE:sIzE+hEiGhT,sIzE:sIzE+wIdTh]-iNtEgRaL[:hEiGhT,sIzE:sIzE+wIdTh]-iNtEgRaL[sIzE:sIzE+hEiGhT,:wIdTh]+iNtEgRaL[:hEiGhT,:wIdTh]
    return gRaY<wInDoW/(sIzE*sIzE)*0.9
def RuNs(lInE):cHaNgE=numpy.flatnonzero(lInE[1:]!=lInE[:-1])+1;sTaRtS=numpy.concatenate(([0],cHaNgE));lEnGtHs=numpy.concatenate((cHaNgE,[len(lInE)]))-sTaRtS;return sTaRtS.tolist(),lEnGtHs.tolist(),lInE[sTaRtS].tolist()
def MaTcHRuNs(lEnGtHs):
    tOtAl=sum(lEnGtHs)
    if tOtAl<7:return 0.0
    mOdUlE=tOtAl/7.0
    for lEnGtH,wEiGhT in zip(lEnGtHs,(1,1,3,1,1)):
        if abs(lEnGtH-wEiGhT*mOdUlE)>mOdUlE*0.7:return 0.0
    return mOdUlE
def AxIsMaTcH(lInE,pOsItIoN):
    sTaRtS,lEnGtHs,vAlUeS=RuNs(lInE);iNdEx=bisect.bisect_right(sTaRtS,pOsItIoN)-1
    if iNdEx<2 or iNdEx+2>=len(lEnGtHs) or not vAlUeS[iNdEx]:return None
    sEgMeNt=lEnGtHs[iNdEx-2:iNdEx+3];mOdUlE=MaTcHRuNs(sEgMeNt)
    if not mOdUlE:return None
    return sTaRtS[iNdEx-2]+sum(sEgMeNt)/2.0-0.5,mOdUlE
def FiNdFiNdErS(bInArY):
    fOuNd=[]
    for y in range(bInArY.shape[0]):
        sTaRtS,lEnGtHs,vAlUeS=RuNs(bInArY[y])
        for i in range(len(lEnGtHs)-4):
            if not vAlUeS[i]:continue
            mOdUlE=MaTcHRuNs(lEnGtHs[i:i+5])
            if not mOdUlE:continue
            cx=sTaRtS[i]+sum(lEnGtHs[i:i+5])/2.0-0.5;nEaR=[f for f in fOuNd if abs(cx-f[0])<2*f[2] and abs(y-f[1])<2*f[2]]
            if nEaR:nEaR[0][3]+=1;continue
            vErTiCaL=AxIsMaTcH(bInArY[:,int(round(cx))],y)
            if vErTiCaL is None:continue
            hOrIzOnTaL=AxIsMaTcH(bInArY[int(round(vErTiCaL[0]))],int(round(cx)))
            if hOrIzOnTaL is None or not 0.6<vErTiCaL[1]/mOdUlE<1.6:continue
            fOuNd.append([hOrIzOnTaL[0],vErTiCaL[0],(mOdUlE+vErTiCaL[1]+hOrIzOnTaL[1])/3,1])
    return [tuple(f[:3]) for f in sorted((f for f in fOuNd if f[3]>=2),key=lambda f:-f[3])[:24]]
def ArRaNgEmEnTs(fInDeRs):
    oPtIoNs=[]
    for tRiO in itertools.combinations(fInDeRs,3):
        bEsT=None
        for k in range(3):
            cOrNeR=tRiO[k];p,q=[tRiO[j] for j in range(3) if j!=k];lEg1,lEg2=math.dist(cOrNeR[:2],p[:2]),math.dist(cOrNeR[:2],q[:2]);hYpOtEnUsE=math.dist(p[:2],q[:2])
            if not (lEg1 and lEg2 and hYpOtEnUsE):continue
            mOdUlEs=[f[2] for f in tRiO];sCoRe=abs(lEg1-lEg2)/max(lEg1,lEg2)+abs(hYpOtEnUsE-math.hypot(lEg1,lEg2))/hYpOtEnUsE+(max(mOdUlEs)-min(mOdUlEs))/max(mOdUlEs)
            if min(lEg1,lEg2)>=10*min(mOdUlEs) and (bEsT is None or sCoRe<bEsT[0]):bEsT=(sCoRe,cOrNeR,p,q,sum(mOdUlEs)/3)
        if bEsT and bEsT[0]<0.5:oPtIoNs.append(bEsT)
    return sorted(oPtIoNs,key=lambda oPtIoN:oPtIoN[0])[:4]
def SaMpLe(bInArY,tl,tr,bl,dImEnSiOn):
    sTePs=dImEnSiOn-7;ux,uy=(tr[0]-tl[0])/sTePs,(tr[1]-tl[1])/sTePs;vx,vy=(bl[0]-tl[0])/sTePs,(bl[1]-tl[1])/sTePs;oFfSeTs=numpy.arange(dImEnSiOn)-3.0;gx,gy=numpy.meshgrid(oFfSeTs,oFfSeTs);xs=numpy.rint(tl[0]+ux*gx+vx*gy).astype(int);ys=numpy.rint(tl[1]+uy*gx+vy*gy).astype(int);hEiGhT,wIdTh=bInArY.shape
    if xs.min()<1 or ys.min()<1 or xs.max()>wIdTh-2 or ys.max()>hEiGhT-2:raise QrErRoR("The QR code is cut off.")
    vOtEs=bInArY[ys,xs].astype(int)+bInArY[ys,xs-1]+bInArY[ys,xs+1]+bInArY[ys-1,xs]+bInArY[ys+1,xs]
    return vOtEs>=3
def DeCoDeBiNaRy(bInArY):
    fInDeRs=FiNdFiNdErS(bInArY)
    if len(fInDeRs)<3:return ""
    for _,cOrNeR,p,q,mOdUlE in ArRaNgEmEnTs(fInDeRs):
        if (p[0]-cOrNeR[0])*(q[1]-cOrNeR[1])-(p[1]-cOrNeR[1])*(q[0]-cOrNeR[0])<0:p,q=q,p
        eStImAtE=((math.dist(cOrNeR[:2],p[:2])+math.dist(cOrNeR[:2],q[:2]))/2/mOdUlE+7-17)/4
        for vErSiOn in sorted({max(1,min(40,round(eStImAtE)+sHiFt)) for sHiFt in (-1,0,1)},key=lambda v:abs(v-eStImAtE)):
            try:mAtRiX=SaMpLe(bInArY,cOrNeR,p,q,17+4*vErSiOn);return DeCoDeMaTrIx(mAtRiX)
            except (QrErRoR,ValueError,IndexError):continue
    return ""
def BuIlTiNDeCoDe(iMaGe):
    bAsE=iMaGe.convert("L");sCaLeS=(1.0,2.0) if max(bAsE.size)<=1600 else (1.0,)
    for sCaLe in sCaLeS:
        sCaLeD=bAsE if sCaLe==1.0 else bAsE.resize((int(bAsE.width*sCaLe),int(bAsE.height*sCaLe)),Image.BICUBIC);gRaY=numpy.array(sCaLeD)
        for bInArY in (gRaY<=OtSu(gRaY),AdApTiVe(gRaY)):
            for cAnDiDaTe in (bInArY,~bInArY):
                tExT=DeCoDeBiNaRy(cAnDiDaTe)
                if tExT:return tExT
    return ""
def QrCaNdIdAtEs(iMaGe):
    import numpy
    gRaY=numpy.array(iMaGe.convert("L"));hEiGhT,wIdTh=gRaY.shape
    yield gRaY
    bOxEs=[]
    try:import cv2
    except ImportError:cv2=None
    if cv2 is not None:
        for tHrEsHoLd in (200,128):
            mAsK=(gRaY>tHrEsHoLd).astype(numpy.uint8)*255
            for cOnToUr in cv2.findContours(mAsK,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[-2]:
                x,y,bOxWiDtH,bOxHeIgHt=cv2.boundingRect(cOnToUr)
                if bOxWiDtH*bOxHeIgHt>0.002*wIdTh*hEiGhT and 0.6<bOxWiDtH/bOxHeIgHt<1.6:bOxEs.append((bOxWiDtH*bOxHeIgHt,x,y,bOxWiDtH,bOxHeIgHt))
    wInDoWs=[bOx[1:] for bOx in sorted(bOxEs,reverse=True)[:6]]
    for fRaCtIoN in (0.6,0.4):
        sIzE=max(1,int(min(wIdTh,hEiGhT)*fRaCtIoN))
        for tOp in range(0,max(1,hEiGhT-sIzE+1),max(1,sIzE//2)):
            for lEfT in range(0,max(1,wIdTh-sIzE+1),max(1,sIzE//2)):wInDoWs.append((lEfT,tOp,sIzE,sIzE))
    for x,y,bOxWiDtH,bOxHeIgHt in wInDoWs:
        mArGiN=int(max(bOxWiDtH,bOxHeIgHt)*0.1);cRoP=gRaY[max(0,y-mArGiN):y+bOxHeIgHt+mArGiN,max(0,x-mArGiN):x+bOxWiDtH+mArGiN];sIdE=min(cRoP.shape)
        if sIdE==0:continue
        if sIdE<300:sCaLe=300/sIdE;rEsIzEd=Image.fromarray(cRoP).resize((int(cRoP.shape[1]*sCaLe),int(cRoP.shape[0]*sCaLe)),Image.BICUBIC);cRoP=numpy.array(rEsIzEd)
        yield numpy.pad(cRoP,40,constant_values=255)
def DeCoDeOpEnCv(aRrAyS):
    import cv2
    dEtEcToR=cv2.QRCodeDetector()
    for aRrAy in aRrAyS:
        for vArIaNt in (aRrAy,255-aRrAy):
            tExT=dEtEcToR.detectAndDecode(vArIaNt)[0]
            if tExT:return tExT
    return ""
def DeCoDePyZbAr(aRrAyS):
    from pyzbar.pyzbar import decode
    for aRrAy in aRrAyS:
        for vArIaNt in (aRrAy,255-aRrAy):
            fOuNd=decode(Image.fromarray(vArIaNt))
            if fOuNd:return fOuNd[0].data.decode("utf-8","ignore")
    return ""
def DeCoDeQrImAgE(iMaGe):
    if iMaGe.width*iMaGe.height>xMp:raise QrErRoR("The image is too large.")
    iMaGe=ImageOps.exif_transpose(iMaGe);tExT=BuIlTiNDeCoDe(iMaGe)
    if tExT:return tExT
    for dEcOdEr in (DeCoDeOpEnCv,DeCoDePyZbAr):
        try:tExT=dEcOdEr(QrCaNdIdAtEs(iMaGe))
        except ImportError:continue
        if tExT:return tExT
    raise QrErRoR("No QR code was found. Send a sharper screenshot as a File.")
def ReAdQrByTeS(dAtA):
    try:iMaGe=Image.open(io.BytesIO(dAtA));iMaGe.load()
    except (OSError,ValueError):raise QrErRoR("Could not read the image.")
    return DeCoDeQrImAgE(iMaGe)
