import argparse;import base64;import binascii;import bisect;import functools;import hashlib;import html;import io;import itertools;import math;import numpy;import json;import logging;import os;import pyotp;import re;import secrets;import shutil;import sys;import telebot;import tempfile;import threading;import time;from collections import defaultdict,deque;from contextlib import contextmanager;from cryptography.fernet import Fernet,InvalidToken;from datetime import datetime,timezone;from functools import wraps;from pathlib import Path;from PIL import Image,ImageOps;from telebot import types;from telebot.apihelper import ApiTelegramException;from urllib.parse import parse_qs,unquote,urlparse
from xCoRe import *
from xQR import *
xDi="6032693626394382504";xRi="5244758760429213978"
xSe={"Google":"5845741559789653302","Gmail":"6118546560897781055","Google Workspace":"5845741559789653302","Microsoft Account":"5812213339975060848","Outlook":"5267375637303145924","Office 365":"5267375637303145924","Amazon":"4995019580536524226","Dropbox":"5332691919392746259","WordPress":"5301281509297103335","Facebook":"5337289888041547551","Instagram":"5348533850429470257","Discord":"5395431689256185012","Reddit":"5330321861949539755","TikTok":"5194957154343206194","X (Twitter)":"5424815982889672357","Snapchat":"5330248916224983855","Twitch":"5287487629120515047","LinkedIn":"5346024520081751155","GitHub":"5314703247737376876","GitLab":"5276529879058226716","Bitbucket":"6032693626394382504","Cloudflare":"6032693626394382504","Slack":"4994972469040251302","Zoom":"5881799193219043268","Canva":"6100366144722438297","Adobe":"5197405500450294067","PlayStation Network":"5075765983608570983","Nintendo Account":"5812405990733122970","Roblox":"5472324720684718244","1Password":"6032693626394382504","KeePass":"6032693626394382504"}
xIa={"Twitter":"X (Twitter)","X":"X (Twitter)","Microsoft":"Microsoft Account","Office":"Office 365","PlayStation":"PlayStation Network","PSN":"PlayStation Network","Nintendo":"Nintendo Account"}
def IcOnKeY(tExT):return re.sub(r"[^a-z0-9]","",tExT.lower())
xIk={IcOnKeY(nAmE):iCoN for nAmE,iCoN in xSe.items()};xIk.update({IcOnKeY(aLiAs):xSe[nAmE] for aLiAs,nAmE in xIa.items()});xIs=sorted((kEy for kEy in xIk if len(kEy)>=4),key=len,reverse=True)
def SeRvIcEIcOn(lAbEl):
    kEy=IcOnKeY(lAbEl)
    if kEy in xIk:return xIk[kEy]
    for nAmE in xIs:
        if nAmE in kEy:return xIk[nAmE]
    return xDi
class BuTtOn(types.InlineKeyboardButton):
    def __init__(self,tExT,sTyLe=None,iCoN=None,**kWaRgS):super().__init__(tExT,**kWaRgS);self.eXtRa={kEy:vAlUe for kEy,vAlUe in (("style",sTyLe),("icon_custom_emoji_id",iCoN)) if vAlUe}
    def to_dict(self):dAtA=super().to_dict();dAtA.update(self.eXtRa);return dAtA
def MaRkUp(*rOwS):
    mArKuP=types.InlineKeyboardMarkup()
    for rOw in rOwS:mArKuP.row(*rOw)
    return mArKuP
def StYlEd(tExT,fEaTuReS,sTyLe=None,iCoN=None,**kWaRgS):return BuTtOn(tExT,sTyLe if fEaTuReS["styles"] else None,iCoN if fEaTuReS["icons"] else None,**kWaRgS)
def CoDeBuTtOn(aCcOuNt,sHoWCoDeS,NoW,fEaTuReS):
    lAbEl=aCcOuNt["issuer"] or aCcOuNt["name"];iCoN=SeRvIcEIcOn(lAbEl);tExT=f"{lAbEl[:20]} {aCcOuNt['display']}"
    if not sHoWCoDeS:return StYlEd(f"{lAbEl[:20]} Reveal",fEaTuReS,"primary",iCoN,callback_data=f"show:{aCcOuNt['id']}")
    if NoW>=aCcOuNt["expires"]:return StYlEd(tExT,fEaTuReS,"danger",iCoN,callback_data="menu:refresh")
    cOpYcLaSs=getattr(types,"CopyTextButton",None)
    if cOpYcLaSs is None:return StYlEd(tExT,fEaTuReS,"success",iCoN,callback_data=f"show:{aCcOuNt['id']}")
    return StYlEd(tExT,fEaTuReS,"success",iCoN,copy_text=cOpYcLaSs(text=aCcOuNt["code"]))
def MaInMeNu(aCcOuNtS,sHoWCoDeS,NoW,fEaTuReS):rOwS=[[CoDeBuTtOn(aCcOuNt,sHoWCoDeS,NoW,fEaTuReS)] for aCcOuNt in aCcOuNtS];rOwS.append([StYlEd("REFRESH",fEaTuReS,"primary",xRi,callback_data="menu:refresh"),StYlEd("MENU",fEaTuReS,"danger",callback_data="menu:more")]);return MaRkUp(*rOwS)
def ExTrAsMeNu():return MaRkUp([BuTtOn("ADD ACCOUNT",callback_data="menu:add"),BuTtOn("ACCOUNTS",callback_data="menu:accounts")],[BuTtOn("SETTINGS",callback_data="menu:settings")],[BuTtOn("BACK",callback_data="menu:home")])
def AcCoUnTsMeNu(aCcOuNtS,fEaTuReS):
    rOwS=[]
    for aCcOuNt in aCcOuNtS:lAbEl=" - ".join(pArT[:16] for pArT in (aCcOuNt["issuer"],aCcOuNt["name"]) if pArT);rOwS.append([StYlEd(lAbEl,fEaTuReS,None,SeRvIcEIcOn(aCcOuNt["issuer"] or aCcOuNt["name"]),callback_data=f"acc:info:{aCcOuNt['id']}")])
    rOwS.append([BuTtOn("BACK",callback_data="menu:more")]);return MaRkUp(*rOwS)
def AdDMeNu():return MaRkUp([BuTtOn("SCAN QR",callback_data="menu:qr")],[BuTtOn("OTPAUTH URI",callback_data="menu:uri")],[BuTtOn("MANUAL SETUP",callback_data="menu:manual")],[BuTtOn("BACK",callback_data="menu:more")])
def BaCkOnLy(tArGeT="menu:home"):return MaRkUp([BuTtOn("BACK",callback_data=tArGeT)])
def CaNcElOnLy():return MaRkUp([BuTtOn("CANCEL",callback_data="menu:cancel")])
def AcCoUnTDeTaIlS(aCcOuNtId):return MaRkUp([BuTtOn("Rename",callback_data=f"acc:ren:{aCcOuNtId}"),BuTtOn("Delete",callback_data=f"acc:del:{aCcOuNtId}")],[BuTtOn("BACK",callback_data="menu:accounts")])
def CoNfIrMDeLeTe(aCcOuNtId):return MaRkUp([BuTtOn("CONFIRM DELETE",callback_data=f"acc:delc:{aCcOuNtId}")],[BuTtOn("CANCEL",callback_data="menu:accounts")])
def SeTtInGsMeNu(sHoWCoDeS):sTaTe="ON" if sHoWCoDeS else "OFF";return MaRkUp([BuTtOn(f"Codes on dashboard: {sTaTe}",callback_data="set:codes")],[BuTtOn("BACK",callback_data="menu:more")])
xLg=logging.getLogger("xmasry");xIp=re.compile(r"^[0-9a-f]{8}$");xR="\u2500"*18
class RaTeLiMiTeR:
    def __init__(self,lImIt,wInDoW):self.lImIt=lImIt;self.wInDoW=wInDoW;self.hItS=defaultdict(deque);self.lOcK=threading.Lock()
    def AlLoW(self,uSeRId):
        NoW=time.monotonic()
        with self.lOcK:
            hItS=self.hItS[uSeRId]
            while hItS and NoW-hItS[0]>self.wInDoW:hItS.popleft()
            if len(hItS)>=self.lImIt:return False
            hItS.append(NoW);return True
def EsC(vAlUe):return html.escape(str(vAlUe),quote=False)
def TiTlE(aCcOuNt):return EsC(aCcOuNt["issuer"] or aCcOuNt["name"])
def BaR(rEmAiNiNg,pErIoD,wIdTh=10):fIlLeD=max(0,min(wIdTh,round(wIdTh*rEmAiNiNg/pErIoD)));return "\u25b0"*fIlLeD+"\u25b1"*(wIdTh-fIlLeD)
def PaNeL(hEaDiNg,*lInEs):
    bOdY="\n".join(lInEs).replace("<b>","").replace("</b>","");hEaD=f"<b>{hEaDiNg}</b>\n\n" if hEaDiNg else "\n"
    return f"<b>{xB}\n{xR}</b>\n{hEaD}<b>{bOdY}</b>\n\n<b><i>{xC}</i></b>"
def ReGiStErHaNdLeRs(bOt,mAnAgEr):
    sTaTeS={};lImItEr=RaTeLiMiTeR(xRa,xRw)
    def GeTStAtE(uSeRId):
        sTaTe=sTaTeS.get(uSeRId)
        if sTaTe and time.monotonic()-sTaTe["ts"]>xSs:sTaTeS.pop(uSeRId,None);return None
        return sTaTe
    def SeTStAtE(uSeRId,sTeP,mEsSaGeId,**dAtA):sTaTeS[uSeRId]={"step":sTeP,"message_id":mEsSaGeId,"data":dAtA,"ts":time.monotonic()}
    fEaTuReS={"icons":True,"styles":True};lIvE={};lIvELoCk=threading.RLock()
    def DeLiVeR(cHaTId,mEsSaGeId,tExT,mAkEmArKuP,rEsEnD=True):
        for _ in range(3):
            try:
                mArKuP=mAkEmArKuP()
                if mEsSaGeId is not None:bOt.edit_message_text(tExT,cHaTId,mEsSaGeId,reply_markup=mArKuP);return mEsSaGeId
                return bOt.send_message(cHaTId,tExT,reply_markup=mArKuP).message_id
            except ApiTelegramException as eRrOr:
                rEaSoN=str(eRrOr).lower()
                if "message is not modified" in rEaSoN:return mEsSaGeId
                if any(wOrD in rEaSoN for wOrD in ("icon","style","emoji","button")):
                    if fEaTuReS["icons"]:fEaTuReS["icons"]=False;continue
                    if fEaTuReS["styles"]:fEaTuReS["styles"]=False;continue
                if mEsSaGeId is None or not rEsEnD:raise
                xLg.warning("Edit failed (%s); sending a new message.",eRrOr.error_code);mEsSaGeId=None
        return bOt.send_message(cHaTId,tExT,reply_markup=mAkEmArKuP()).message_id
    def ReNdEr(cHaTId,mEsSaGeId,tExT,mArKuP):return DeLiVeR(cHaTId,mEsSaGeId,tExT,lambda:mArKuP)
    def StOpLiVe(uSeRId):
        eNtRy=lIvE.pop(uSeRId,None)
        if eNtRy and eNtRy.get("timer"):eNtRy["timer"].cancel()
    def DaShBoArDTeXt(vIeWs,nOtIcE,NoW):
        lInEs=[]
        if nOtIcE:lInEs+=[f"<b>{EsC(nOtIcE)}</b>",""]
        if not vIeWs:lInEs.append("No accounts yet. Use ADD ACCOUNT to get started.")
        for iNdEx,vIeW in enumerate(vIeWs,1):
            lInEs.append(f"<b>{iNdEx}. {TiTlE(vIeW)}</b>")
            if vIeW["name"] and vIeW["issuer"]:lInEs.append(EsC(vIeW["name"]))
            lEfT=vIeW["expires"]-int(NoW);lInEs.append(f"{lEfT:>2}s  {BaR(lEfT,vIeW['period'])}" if lEfT>0 else "Expired. Tap REFRESH for a new code.");lInEs.append("")
        return PaNeL(None,*lInEs).replace("\n\n\n","\n\n")
    def ScHeDuLe(uSeRId):
        eNtRy=lIvE.get(uSeRId)
        if eNtRy is None or not eNtRy["show"]:return
        uPcOmInG=[vIeW["expires"] for vIeW in eNtRy["views"] if vIeW["expires"]>time.time()]
        if not uPcOmInG:return
        tImEr=threading.Timer(max(0.2,min(uPcOmInG)-time.time()+0.3),ExPiRe,(uSeRId,eNtRy["token"]));tImEr.daemon=True;eNtRy["timer"]=tImEr;tImEr.start()
    def ExPiRe(uSeRId,tOkEn):
        with lIvELoCk:
            eNtRy=lIvE.get(uSeRId)
            if eNtRy is None or eNtRy["token"] is not tOkEn:return
            NoW=time.time()
            try:DeLiVeR(eNtRy["chat"],eNtRy["mid"],DaShBoArDTeXt(eNtRy["views"],None,NoW),lambda:MaInMeNu(eNtRy["views"],eNtRy["show"],NoW,fEaTuReS),rEsEnD=False)
            except Exception as eRrOr:xLg.warning("Expiry update failed: %s",type(eRrOr).__name__);lIvE.pop(uSeRId,None);return
            ScHeDuLe(uSeRId)
    def DaShBoArD(uSeRId,cHaTId,mEsSaGeId,nOtIcE=None):
        with lIvELoCk:StOpLiVe(uSeRId);NoW=time.time();vIeWs=mAnAgEr.CoDeS(uSeRId,NoW);sHoW=mAnAgEr.ShOwCoDeS(uSeRId);mId=DeLiVeR(cHaTId,mEsSaGeId,DaShBoArDTeXt(vIeWs,nOtIcE,NoW),lambda:MaInMeNu(vIeWs,sHoW,NoW,fEaTuReS));lIvE[uSeRId]={"chat":cHaTId,"mid":mId,"views":vIeWs,"show":sHoW,"token":object(),"timer":None};ScHeDuLe(uSeRId);return mId
    def ScReEn(cHaTId,mEsSaGeId,hEaDiNg,mArKuP,*lInEs):
        with lIvELoCk:StOpLiVe(cHaTId);return ReNdEr(cHaTId,mEsSaGeId,PaNeL(hEaDiNg,*lInEs),mArKuP)
    def PrIvAtEOnLy(uSeR):return uSeR is not None and not uSeR.is_bot
    def GuArDeDMeSsAgE(fUnC):
        @wraps(fUnC)
        def WrApPeR(mEsSaGe):
            if mEsSaGe.chat.type!="private" or not PrIvAtEOnLy(mEsSaGe.from_user):return
            if not lImItEr.AlLoW(mEsSaGe.from_user.id):return
            try:fUnC(mEsSaGe)
            except StOrEErRoR as eRrOr:bOt.send_message(mEsSaGe.chat.id,f"<b>Storage error\n{EsC(eRrOr)}</b>")
            except Exception as eRrOr:xLg.error("Unhandled %s in %s",type(eRrOr).__name__,fUnC.__name__);bOt.send_message(mEsSaGe.chat.id,"<b>Something went wrong. Please try again.</b>")
        return WrApPeR
    def GuArDeDCaLlBaCk(fUnC):
        @wraps(fUnC)
        def WrApPeR(cAlL):
            mEsSaGe=cAlL.message
            if mEsSaGe is None or mEsSaGe.chat.type!="private" or not PrIvAtEOnLy(cAlL.from_user):bOt.answer_callback_query(cAlL.id);return
            if mEsSaGe.chat.id!=cAlL.from_user.id:bOt.answer_callback_query(cAlL.id);return
            if not lImItEr.AlLoW(cAlL.from_user.id):bOt.answer_callback_query(cAlL.id,"Too many requests. Slow down.");return
            try:fUnC(cAlL)
            except StOrEErRoR as eRrOr:bOt.answer_callback_query(cAlL.id,str(eRrOr)[:190],show_alert=True)
            except Exception as eRrOr:xLg.error("Unhandled %s in %s",type(eRrOr).__name__,fUnC.__name__);bOt.answer_callback_query(cAlL.id,"Something went wrong.")
        return WrApPeR
    def DeLeTeQuIeTlY(cHaTId,mEsSaGeId):
        try:bOt.delete_message(cHaTId,mEsSaGeId)
        except ApiTelegramException:pass
    @bOt.message_handler(commands=["start"])
    @GuArDeDMeSsAgE
    def StArT(mEsSaGe):sTaTeS.pop(mEsSaGe.from_user.id,None);DeLeTeQuIeTlY(mEsSaGe.chat.id,mEsSaGe.message_id);DaShBoArD(mEsSaGe.from_user.id,mEsSaGe.chat.id,None)
    @bOt.message_handler(content_types=["video","animation"])
    @GuArDeDMeSsAgE
    def ReJeCtMeDiA(mEsSaGe):DeLeTeQuIeTlY(mEsSaGe.chat.id,mEsSaGe.message_id);bOt.send_message(mEsSaGe.chat.id,"<b>Only photos or image files are accepted.</b>")
    @bOt.message_handler(content_types=["photo","document"])
    @GuArDeDMeSsAgE
    def ImPoRtQrImAgE(mEsSaGe):
        uSeRId,cHaTId=mEsSaGe.from_user.id,mEsSaGe.chat.id;sTaTe=sTaTeS.pop(uSeRId,None);pAnElId=sTaTe["message_id"] if sTaTe else None;iTeM=mEsSaGe.photo[-1] if mEsSaGe.photo else mEsSaGe.document
        if not mEsSaGe.photo and not (iTeM.mime_type or "").startswith("image/"):DeLeTeQuIeTlY(cHaTId,mEsSaGe.message_id);ScReEn(cHaTId,pAnElId,"Scan QR",BaCkOnLy(),"<b>Only image files are accepted.</b>");return
        if (iTeM.file_size or 0)>xMb:DeLeTeQuIeTlY(cHaTId,mEsSaGe.message_id);ScReEn(cHaTId,pAnElId,"Scan QR",BaCkOnLy(),"<b>The image is larger than 5 MB.</b>");return
        try:dAtA=bOt.download_file(bOt.get_file(iTeM.file_id).file_path)
        finally:DeLeTeQuIeTlY(cHaTId,mEsSaGe.message_id)
        try:aCcOuNt=mAnAgEr.AdDFrOmUrI(uSeRId,ReAdQrByTeS(dAtA))
        except (QrErRoR,AcCoUnTErRoR) as eRrOr:ScReEn(cHaTId,pAnElId,"Scan QR",BaCkOnLy(),f"<b>{EsC(eRrOr)}</b>","","Send another screenshot or press BACK.");return
        DaShBoArD(uSeRId,cHaTId,pAnElId,nOtIcE=f"Account added: {aCcOuNt['issuer'] or aCcOuNt['name']}")
    def FiNiShAdD(uSeRId,cHaTId,sTaTe,aCcOuNt):sTaTeS.pop(uSeRId,None);lAbEl=aCcOuNt["issuer"] or aCcOuNt["name"];DaShBoArD(uSeRId,cHaTId,sTaTe["message_id"],nOtIcE=f"Account added: {lAbEl}")
    def ReTrYPrOmPt(cHaTId,sTaTe,hEaDiNg,eRrOr,mArKuP):ScReEn(cHaTId,sTaTe["message_id"],hEaDiNg,mArKuP,f"<b>{EsC(eRrOr)}</b>","","Send a corrected value or press CANCEL.")
    @bOt.message_handler(content_types=["text"],func=lambda m:not (m.text or "").startswith("/start"))
    @GuArDeDMeSsAgE
    def TeXtInPuT(mEsSaGe):
        uSeRId,cHaTId=mEsSaGe.from_user.id,mEsSaGe.chat.id;sTaTe=GeTStAtE(uSeRId)
        if sTaTe is None:DeLeTeQuIeTlY(cHaTId,mEsSaGe.message_id);DaShBoArD(uSeRId,cHaTId,None);return
        vAlUe=(mEsSaGe.text or "").strip();DeLeTeQuIeTlY(cHaTId,mEsSaGe.message_id);sTeP=sTaTe["step"]
        if len(vAlUe)>xMi:ReTrYPrOmPt(cHaTId,sTaTe,"Input too long","That message is too long.",CaNcElOnLy());return
        if sTeP=="uri":
            try:aCcOuNt=mAnAgEr.AdDFrOmUrI(uSeRId,vAlUe)
            except AcCoUnTErRoR as eRrOr:ReTrYPrOmPt(cHaTId,sTaTe,"OTPAUTH URI",eRrOr,CaNcElOnLy());return
            FiNiShAdD(uSeRId,cHaTId,sTaTe,aCcOuNt)
        elif sTeP=="m_issuer":SeTStAtE(uSeRId,"m_name",sTaTe["message_id"],issuer=vAlUe);ScReEn(cHaTId,sTaTe["message_id"],"Manual setup (2/3)",CaNcElOnLy(),"Send the account email or username.")
        elif sTeP=="m_name":SeTStAtE(uSeRId,"m_secret",sTaTe["message_id"],issuer=sTaTe["data"]["issuer"],name=vAlUe);ScReEn(cHaTId,sTaTe["message_id"],"Manual setup (3/3)",CaNcElOnLy(),"Send the Base32 secret key.","Your message is deleted right after it is read and the key is never repeated.")
        elif sTeP=="m_secret":
            try:aCcOuNt=mAnAgEr.AdDAcCoUnT(uSeRId,sTaTe["data"]["issuer"],sTaTe["data"]["name"],vAlUe)
            except AcCoUnTErRoR as eRrOr:ReTrYPrOmPt(cHaTId,sTaTe,"Manual setup (3/3)",eRrOr,CaNcElOnLy());return
            FiNiShAdD(uSeRId,cHaTId,sTaTe,aCcOuNt)
        elif sTeP=="qr":ReTrYPrOmPt(cHaTId,sTaTe,"Scan QR","Please send an image, not text.",CaNcElOnLy())
        elif sTeP=="rename":
            try:mAnAgEr.ReNaMeAcCoUnT(uSeRId,sTaTe["data"]["account_id"],vAlUe)
            except AcCoUnTErRoR as eRrOr:ReTrYPrOmPt(cHaTId,sTaTe,"Rename account",eRrOr,CaNcElOnLy());return
            sTaTeS.pop(uSeRId,None);DaShBoArD(uSeRId,cHaTId,sTaTe["message_id"],nOtIcE="Account renamed")
    def AcCoUnTOrAlErT(cAlL,aCcOuNtId):
        if not xIp.match(aCcOuNtId):bOt.answer_callback_query(cAlL.id,"Invalid request.");return None
        aCcOuNt=mAnAgEr.GeTAcCoUnT(cAlL.from_user.id,aCcOuNtId)
        if aCcOuNt is None:bOt.answer_callback_query(cAlL.id,"Account not found.")
        return aCcOuNt
    def RoUtEMeNu(cAlL,aCtIoN):
        uSeRId,cHaTId,mEsSaGeId=cAlL.from_user.id,cAlL.message.chat.id,cAlL.message.message_id
        if aCtIoN in ("home","refresh","cancel"):
            if aCtIoN!="refresh":sTaTeS.pop(uSeRId,None)
            DaShBoArD(uSeRId,cHaTId,mEsSaGeId)
        elif aCtIoN=="more":ScReEn(cHaTId,mEsSaGeId,"Menu",ExTrAsMeNu(),"Choose an option.")
        elif aCtIoN=="accounts":
            aCcOuNtS=mAnAgEr.LiStAcCoUnTs(uSeRId)
            with lIvELoCk:StOpLiVe(uSeRId);DeLiVeR(cHaTId,mEsSaGeId,PaNeL("Accounts","Select an account to view, rename or delete." if aCcOuNtS else "No accounts yet."),lambda:AcCoUnTsMeNu(aCcOuNtS,fEaTuReS))
        elif aCtIoN=="add":ScReEn(cHaTId,mEsSaGeId,"Add account",AdDMeNu(),"Choose an import method.")
        elif aCtIoN=="qr":SeTStAtE(uSeRId,"qr",mEsSaGeId);ScReEn(cHaTId,mEsSaGeId,"Scan QR",CaNcElOnLy(),"Send a screenshot of the QR code here. For best quality send it as a File.","The bot finds and decodes the QR on this device with no online service, then deletes your image.","Telegram still carries the image in transit. To avoid that, run qr_local.py on your device.")
        elif aCtIoN=="uri":SeTStAtE(uSeRId,"uri",mEsSaGeId);ScReEn(cHaTId,mEsSaGeId,"OTPAUTH URI",CaNcElOnLy(),"Send your otpauth://totp/... URI as a message.","It is deleted from the chat right after it is read and is never logged or repeated.")
        elif aCtIoN=="manual":SeTStAtE(uSeRId,"m_issuer",mEsSaGeId);ScReEn(cHaTId,mEsSaGeId,"Manual setup (1/3)",CaNcElOnLy(),"Send the service name, for example GitHub.")
        elif aCtIoN=="settings":sHoW=mAnAgEr.ShOwCoDeS(uSeRId);cOuNt=len(mAnAgEr.LiStAcCoUnTs(uSeRId));ScReEn(cHaTId,mEsSaGeId,"Settings",SeTtInGsMeNu(sHoW),f"Accounts: {cOuNt} of {xMa}","When codes are OFF, use Reveal to see a code in a private pop-up.")
        bOt.answer_callback_query(cAlL.id,"Updated" if aCtIoN=="refresh" else None)
    def RoUtEAcCoUnT(cAlL,aCtIoN,aCcOuNtId):
        uSeRId,cHaTId,mEsSaGeId=cAlL.from_user.id,cAlL.message.chat.id,cAlL.message.message_id;aCcOuNt=AcCoUnTOrAlErT(cAlL,aCcOuNtId)
        if aCcOuNt is None:return
        if aCtIoN=="info":cReAtEd=datetime.fromtimestamp(aCcOuNt["created"]).strftime("%Y-%m-%d");ScReEn(cHaTId,mEsSaGeId,"Account details",AcCoUnTDeTaIlS(aCcOuNtId),f"Service: {EsC(aCcOuNt['issuer'] or '-')}",f"Account: {EsC(aCcOuNt['name'] or '-')}",f"Algorithm: {aCcOuNt['algorithm']}",f"Digits: {aCcOuNt['digits']}",f"Period: {aCcOuNt['period']}s",f"Added: {cReAtEd}","Secret: stored encrypted, never displayed")
        elif aCtIoN=="ren":SeTStAtE(uSeRId,"rename",mEsSaGeId,account_id=aCcOuNtId);ScReEn(cHaTId,mEsSaGeId,"Rename account",CaNcElOnLy(),f"Send a new name for {TiTlE(aCcOuNt)}.")
        elif aCtIoN=="del":ScReEn(cHaTId,mEsSaGeId,"Delete account",CoNfIrMDeLeTe(aCcOuNtId),f"Delete <b>{TiTlE(aCcOuNt)}</b>?","This removes it from the bot. Disable 2FA on the service first if you need to keep access.")
        elif aCtIoN=="delc":mAnAgEr.DeLeTeAcCoUnT(uSeRId,aCcOuNtId);DaShBoArD(uSeRId,cHaTId,mEsSaGeId,nOtIcE="Account deleted")
        bOt.answer_callback_query(cAlL.id)
    @bOt.callback_query_handler(func=lambda cAlL:True)
    @GuArDeDCaLlBaCk
    def CaLlBaCkS(cAlL):
        pArTs=(cAlL.data or "").split(":");kInD=pArTs[0]
        if kInD=="menu" and len(pArTs)==2:RoUtEMeNu(cAlL,pArTs[1])
        elif kInD=="acc" and len(pArTs)==3:RoUtEAcCoUnT(cAlL,pArTs[1],pArTs[2])
        elif kInD=="show" and len(pArTs)==2:
            if not xIp.match(pArTs[1]):bOt.answer_callback_query(cAlL.id,"Invalid request.");return
            vIeW=mAnAgEr.CoDeFoR(cAlL.from_user.id,pArTs[1])
            if vIeW is None:bOt.answer_callback_query(cAlL.id,"Account not found.");return
            bOt.answer_callback_query(cAlL.id,f"{vIeW['display']}  ({vIeW['remaining']}s left)",show_alert=True)
        elif kInD=="set" and pArTs[1:]==["codes"]:eNaBlEd=mAnAgEr.ToGgLeShOwCoDeS(cAlL.from_user.id);cOuNt=len(mAnAgEr.LiStAcCoUnTs(cAlL.from_user.id));ScReEn(cAlL.message.chat.id,cAlL.message.message_id,"Settings",SeTtInGsMeNu(eNaBlEd),f"Accounts: {cOuNt} of {xMa}","When codes are OFF, use Reveal to see a code in a private pop-up.");bOt.answer_callback_query(cAlL.id)
        else:bOt.answer_callback_query(cAlL.id,"Unknown action.")
def PaRsEArGs():pArSeR=argparse.ArgumentParser(description="xMaSrY Authenticator bot");pArSeR.add_argument("--backup",action="store_true",help="write a timestamped copy of users.json to backups/");pArSeR.add_argument("--restore",metavar="FILE",help="restore users.json from a backup file");return pArSeR.parse_args()
def MaIn():
    logging.basicConfig(level=logging.INFO,format="%(asctime)s %(levelname)s %(name)s: %(message)s");telebot.logger.setLevel(logging.WARNING);aRgS=PaRsEArGs()
    try:
        dAtAbAsE=DaTaBaSe()
        if aRgS.backup:print(f"Backup written: {dAtAbAsE.BaCkUp()}");return 0
        if aRgS.restore:print(f"Restored {dAtAbAsE.ReStOrE(Path(aRgS.restore))} user record(s).");return 0
    except StOrEErRoR as eRrOr:print(f"Storage error: {eRrOr}");return 1
    bOt=telebot.TeleBot(GeTToKeN(),parse_mode="HTML",threaded=True)
    try:nAmE=bOt.get_me().username
    except Exception as eRrOr:print(f"Could not connect to Telegram ({type(eRrOr).__name__}). Check the token and your connection.");return 1
    ReGiStErHaNdLeRs(bOt,AcCoUnTMaNaGeR(dAtAbAsE))
    try:bOt.delete_my_commands()
    except Exception:pass
    print(f"{xB} is running as @{nAmE}. Press Ctrl+C to stop.");bOt.infinity_polling(skip_pending=True,timeout=20,long_polling_timeout=20);return 0
if __name__=="__main__":
    try:sys.exit(MaIn())
    except KeyboardInterrupt:print("Stopped.")
