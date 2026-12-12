import argparse;import base64;import binascii;import bisect;import functools;import hashlib;import html;import io;import itertools;import math;import numpy;import json;import logging;import os;import pyotp;import re;import secrets;import shutil;import sys;import telebot;import tempfile;import threading;import time;from collections import defaultdict,deque;from contextlib import contextmanager;from cryptography.fernet import Fernet,InvalidToken;from datetime import datetime,timezone;from functools import wraps;from pathlib import Path;from PIL import Image,ImageOps;from telebot import types;from telebot.apihelper import ApiTelegramException;from urllib.parse import parse_qs,unquote,urlparse
xBd=Path(__file__).resolve().parent;xUf=xBd/"users.json";xKf=xBd/"secret.key";xBk=xBd/"backups";xLf=xBd/"users.json.lock";xB="xMaSrY AUTHENTICATOR";xC="DEVELOPED BY @YO4RU";xMa=20;xMt=64;xMi=2048;xSs=300;xRa=12;xRw=10;xLt=10;xLs=30;xTp=re.compile(r"^\d{6,}:[A-Za-z0-9_-]{30,}$")
def GeTToKeN()->str:
    tOkEn="ur_tg_ToKeN";tOkEnFiLe=xBd/"token.txt"
    if not tOkEn and tOkEnFiLe.is_file():tOkEn=tOkEnFiLe.read_text(encoding="utf-8").strip()
    if not tOkEn:
        try:from getpass import getpass;tOkEn=getpass("Bot token (input hidden): ").strip()
        except Exception:tOkEn=input("Bot token: ").strip()
    if not xTp.match(tOkEn):raise SystemExit("Invalid bot token format. Get a token from @BotFather.")
    return tOkEn
class StOrEErRoR(Exception):pass
class KeYFiLeErRoR(StOrEErRoR):pass
class DeCrYpTiOnErRoR(StOrEErRoR):pass
def LoAdOrCrEaTeKeY(kEyPaTh,aLlOwCrEaTe):
    if kEyPaTh.exists():
        kEy=kEyPaTh.read_bytes().strip()
        try:Fernet(kEy)
        except (ValueError,TypeError):raise KeYFiLeErRoR("secret.key is invalid. Restore the original key file.")
        return kEy
    if not aLlOwCrEaTe:raise KeYFiLeErRoR("secret.key is missing but users.json contains data. Restore the original secret.key; a new key cannot decrypt existing records.")
    kEy=Fernet.generate_key();fD=os.open(kEyPaTh,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fD,"wb") as hAnDlE:hAnDlE.write(kEy);hAnDlE.flush();os.fsync(hAnDlE.fileno())
    return kEy
class VaUlT:
    def __init__(self,kEy):self.fErNeT=Fernet(kEy)
    def EnCrYpT(self,rEcOrD):pAyLoAd=json.dumps(rEcOrD,separators=(",",":")).encode("utf-8");return self.fErNeT.encrypt(pAyLoAd).decode("ascii")
    def DeCrYpT(self,tOkEn):
        try:return json.loads(self.fErNeT.decrypt(tOkEn.encode("ascii")))
        except (InvalidToken,ValueError,AttributeError):raise DeCrYpTiOnErRoR("A stored record could not be decrypted. It was left untouched. Check that secret.key matches this users.json.")
xAl={"SHA1":hashlib.sha1,"SHA256":hashlib.sha256,"SHA512":hashlib.sha512};xB3=re.compile(r"[A-Z2-7]+");xCt=re.compile(r"[\x00-\x1f\x7f]")
class ToTpErRoR(ValueError):pass
def ClEaNTeXt(vAlUe,lAbEl):
    tExT=xCt.sub("",str(vAlUe or "")).strip()
    if len(tExT)>xMt:raise ToTpErRoR(f"{lAbEl} must be at most {xMt} characters.")
    return tExT
def NoRmAlIzESeCrEt(rAw):
    sEcReT="".join(str(rAw).split()).replace("-","").upper().rstrip("=")
    if not sEcReT or not xB3.fullmatch(sEcReT):raise ToTpErRoR("Secret must be Base32 (letters A-Z and digits 2-7).")
    try:dEcOdEd=base64.b32decode(sEcReT+"="*(-len(sEcReT)%8))
    except (binascii.Error,ValueError):raise ToTpErRoR("Secret is not valid Base32.")
    if len(dEcOdEd)<10:raise ToTpErRoR("Secret is too short.")
    return sEcReT
def VaLiDaTePaRaMs(aLgOrItHm,dIgItS,pErIoD):
    aLgOrItHm=str(aLgOrItHm).upper()
    if aLgOrItHm not in xAl:raise ToTpErRoR("Unsupported algorithm. Use SHA1, SHA256 or SHA512.")
    try:dIgItS=int(dIgItS);pErIoD=int(pErIoD)
    except (TypeError,ValueError):raise ToTpErRoR("Digits and period must be whole numbers.")
    if not 6<=dIgItS<=8:raise ToTpErRoR("Digits must be between 6 and 8.")
    if not 10<=pErIoD<=120:raise ToTpErRoR("Period must be between 10 and 120 seconds.")
    return aLgOrItHm,dIgItS,pErIoD
def PaRsEOtPaUtH(uRi):
    uRi=str(uRi).strip()
    if not uRi or len(uRi)>xMi:raise ToTpErRoR("Invalid otpauth URI.")
    pArSeD=urlparse(uRi)
    if pArSeD.scheme.lower()=="otpauth-migration":raise ToTpErRoR("Migration exports are not supported. Export accounts one by one.")
    if pArSeD.scheme.lower()!="otpauth":raise ToTpErRoR("The URI must start with otpauth://")
    if pArSeD.netloc.lower()!="totp":raise ToTpErRoR("Only time-based (TOTP) accounts are supported.")
    pArAmS={kEy.lower():vAlUeS[0] for kEy,vAlUeS in parse_qs(pArSeD.query,keep_blank_values=True).items()};lAbEl=unquote(pArSeD.path.lstrip("/"));lAbElIsSuEr,sEpArAtOr,nAmE=lAbEl.partition(":")
    if not sEpArAtOr:lAbElIsSuEr,nAmE="",lAbEl
    iSsUeR=ClEaNTeXt(pArAmS.get("issuer") or lAbElIsSuEr,"Issuer");nAmE=ClEaNTeXt(nAmE,"Account name")
    if not iSsUeR and not nAmE:raise ToTpErRoR("The URI has no issuer or account name.")
    if "secret" not in pArAmS:raise ToTpErRoR("The URI has no secret parameter.")
    aLgOrItHm,dIgItS,pErIoD=VaLiDaTePaRaMs(pArAmS.get("algorithm") or "SHA1",pArAmS.get("digits") or 6,pArAmS.get("period") or 30)
    return {"issuer":iSsUeR,"name":nAmE,"secret":NoRmAlIzESeCrEt(pArAmS["secret"]),"algorithm":aLgOrItHm,"digits":dIgItS,"period":pErIoD}
def CuRrEnTCoDe(aCcOuNt,NoW=None):
    NoW=time.time() if NoW is None else NoW;pErIoD=int(aCcOuNt["period"]);gEnErAtOr=pyotp.TOTP(aCcOuNt["secret"],digits=int(aCcOuNt["digits"]),digest=xAl[aCcOuNt["algorithm"]],interval=pErIoD);mOmEnT=datetime.fromtimestamp(int(NoW),tz=timezone.utc)
    return gEnErAtOr.at(mOmEnT),pErIoD-int(NoW)%pErIoD
def FoRmAtCoDe(cOdE):mIdDlE=len(cOdE)//2;return f"{cOdE[:mIdDlE]} {cOdE[mIdDlE:]}"
class StOrAgEErRoR(StOrEErRoR):pass
def DeFaUlTReCoRd():return {"accounts":[],"settings":{"show_codes":True}}
class DaTaBaSe:
    def __init__(self,uSeRsPaTh=xUf,kEyPaTh=xKf,bAcKuPdIr=xBk,lOcKpAtH=xLf):self.uSeRsPaTh=Path(uSeRsPaTh);self.bAcKuPdIr=Path(bAcKuPdIr);self.lOcKpAtH=Path(lOcKpAtH);self.tHrEaDlOcK=threading.RLock();self.vAuLt=VaUlT(LoAdOrCrEaTeKeY(Path(kEyPaTh),aLlOwCrEaTe=not self.HaSReCoRdS()))
    def HaSReCoRdS(self):
        try:return bool(self.ReAdFiLe()["users"])
        except StOrAgEErRoR:return True
    @staticmethod
    def PaRsE(rAw):
        if not rAw.strip():return {"version":1,"users":{}}
        try:dAtA=json.loads(rAw)
        except ValueError:raise StOrAgEErRoR("users.json is corrupted. Restore it with: python bot.py --restore <backup file>")
        if not isinstance(dAtA,dict) or not isinstance(dAtA.get("users"),dict):raise StOrAgEErRoR("users.json has an unexpected structure. Restore it from a backup.")
        return dAtA
    def ReAdFiLe(self):
        if not self.uSeRsPaTh.exists():return {"version":1,"users":{}}
        return self.PaRsE(self.uSeRsPaTh.read_text(encoding="utf-8"))
    def WrItEFiLe(self,dAtA):
        pAyLoAd=json.dumps(dAtA,indent=2).encode("utf-8")
        if self.uSeRsPaTh.exists():shutil.copyfile(self.uSeRsPaTh,self.uSeRsPaTh.with_name(self.uSeRsPaTh.name+".bak"))
        self.AtOmIcWrItE(pAyLoAd)
    def AtOmIcWrItE(self,pAyLoAd):
        fD,tEmPnAmE=tempfile.mkstemp(dir=self.uSeRsPaTh.parent,prefix=".users-",suffix=".tmp")
        try:
            with os.fdopen(fD,"wb") as hAnDlE:hAnDlE.write(pAyLoAd);hAnDlE.flush();os.fsync(hAnDlE.fileno())
            os.replace(tEmPnAmE,self.uSeRsPaTh)
        except BaseException:Path(tEmPnAmE).unlink(missing_ok=True);raise
    def AcQuIrEFiLeLoCk(self):
        dEaDlInE=time.monotonic()+xLt
        while True:
            try:os.close(os.open(self.lOcKpAtH,os.O_CREAT|os.O_EXCL|os.O_WRONLY));return
            except FileExistsError:
                try:
                    if time.time()-self.lOcKpAtH.stat().st_mtime>xLs:self.lOcKpAtH.unlink(missing_ok=True);continue
                except FileNotFoundError:continue
                if time.monotonic()>dEaDlInE:raise StOrAgEErRoR("Storage is busy. Try again in a moment.")
                time.sleep(0.05)
    @contextmanager
    def LoCkEd(self):
        with self.tHrEaDlOcK:
            self.AcQuIrEFiLeLoCk()
            try:yield
            finally:self.lOcKpAtH.unlink(missing_ok=True)
    def DeCoDe(self,tOkEn):
        if tOkEn is None:return DeFaUlTReCoRd()
        if not isinstance(tOkEn,str):raise StOrAgEErRoR("A stored record has an invalid format and was left untouched.")
        rEcOrD=self.vAuLt.DeCrYpT(tOkEn)
        if not isinstance(rEcOrD,dict) or not isinstance(rEcOrD.get("accounts"),list):raise StOrAgEErRoR("A stored record has an invalid structure and was left untouched.")
        rEcOrD.setdefault("settings",{}).setdefault("show_codes",True);return rEcOrD
    def ReAdUsEr(self,uSeRId):
        with self.LoCkEd():tOkEn=self.ReAdFiLe()["users"].get(str(uSeRId))
        return self.DeCoDe(tOkEn)
    def UpDaTeUsEr(self,uSeRId,mUtAtOr):
        with self.LoCkEd():dAtA=self.ReAdFiLe();rEcOrD=self.DeCoDe(dAtA["users"].get(str(uSeRId)));rEsUlT=mUtAtOr(rEcOrD);dAtA["users"][str(uSeRId)]=self.vAuLt.EnCrYpT(rEcOrD);self.WrItEFiLe(dAtA)
        return rEsUlT
    def BaCkUp(self):
        with self.LoCkEd():
            if not self.uSeRsPaTh.exists():raise StOrAgEErRoR("There is no users.json to back up yet.")
            self.PaRsE(self.uSeRsPaTh.read_text(encoding="utf-8"));self.bAcKuPdIr.mkdir(parents=True,exist_ok=True);tArGeT=self.bAcKuPdIr/f"users-{datetime.now():%Y%m%d-%H%M%S}.json";shutil.copyfile(self.uSeRsPaTh,tArGeT)
        return tArGeT
    def ReStOrE(self,sOuRcE):
        sOuRcE=Path(sOuRcE)
        if not sOuRcE.is_file():raise StOrAgEErRoR("Backup file not found.")
        dAtA=self.PaRsE(sOuRcE.read_text(encoding="utf-8"))
        for tOkEn in dAtA["users"].values():self.DeCoDe(tOkEn)
        with self.LoCkEd():
            if self.uSeRsPaTh.exists():self.bAcKuPdIr.mkdir(parents=True,exist_ok=True);shutil.copyfile(self.uSeRsPaTh,self.bAcKuPdIr/f"pre-restore-{datetime.now():%Y%m%d-%H%M%S}.json")
            self.AtOmIcWrItE(json.dumps(dAtA,indent=2).encode("utf-8"))
        return len(dAtA["users"])
class AcCoUnTErRoR(ValueError):pass
def PuBlIcViEw(aCcOuNt):return {kEy:vAlUe for kEy,vAlUe in aCcOuNt.items() if kEy!="secret"}
class AcCoUnTMaNaGeR:
    def __init__(self,dAtAbAsE):self.Db=dAtAbAsE
    def LiStAcCoUnTs(self,uSeRId):return [PuBlIcViEw(aCcOuNt) for aCcOuNt in self.Db.ReAdUsEr(uSeRId)["accounts"]]
    def GeTAcCoUnT(self,uSeRId,aCcOuNtId):
        for aCcOuNt in self.Db.ReAdUsEr(uSeRId)["accounts"]:
            if aCcOuNt["id"]==aCcOuNtId:return PuBlIcViEw(aCcOuNt)
        return None
    def AdDAcCoUnT(self,uSeRId,issuer,name,secret,algorithm="SHA1",digits=6,period=30):
        try:
            issuer=ClEaNTeXt(issuer,"Service name");name=ClEaNTeXt(name,"Account name")
            if not issuer and not name:raise AcCoUnTErRoR("Service name or account name is required.")
            secret=NoRmAlIzESeCrEt(secret);algorithm,digits,period=VaLiDaTePaRaMs(algorithm,digits,period)
        except ToTpErRoR as eRrOr:raise AcCoUnTErRoR(str(eRrOr))
        def MuTaTe(rEcOrD):
            aCcOuNtS=rEcOrD["accounts"]
            if len(aCcOuNtS)>=xMa:raise AcCoUnTErRoR(f"Account limit reached ({xMa}). Delete one first.")
            if any(iTeM["secret"]==secret for iTeM in aCcOuNtS):raise AcCoUnTErRoR("This account is already saved.")
            aCcOuNt={"id":secrets.token_hex(4),"issuer":issuer,"name":name,"secret":secret,"algorithm":algorithm,"digits":digits,"period":period,"created":int(time.time())}
            aCcOuNtS.append(aCcOuNt);return PuBlIcViEw(aCcOuNt)
        return self.Db.UpDaTeUsEr(uSeRId,MuTaTe)
    def AdDFrOmUrI(self,uSeRId,uRi):
        try:pArSeD=PaRsEOtPaUtH(uRi)
        except ToTpErRoR as eRrOr:raise AcCoUnTErRoR(str(eRrOr))
        return self.AdDAcCoUnT(uSeRId,**pArSeD)
    def DeLeTeAcCoUnT(self,uSeRId,aCcOuNtId):
        def MuTaTe(rEcOrD):bEfOrE=len(rEcOrD["accounts"]);rEcOrD["accounts"]=[iTeM for iTeM in rEcOrD["accounts"] if iTeM["id"]!=aCcOuNtId];return len(rEcOrD["accounts"])<bEfOrE
        return self.Db.UpDaTeUsEr(uSeRId,MuTaTe)
    def ReNaMeAcCoUnT(self,uSeRId,aCcOuNtId,nEwNaMe):
        try:nEwNaMe=ClEaNTeXt(nEwNaMe,"Account name")
        except ToTpErRoR as eRrOr:raise AcCoUnTErRoR(str(eRrOr))
        if not nEwNaMe:raise AcCoUnTErRoR("The name cannot be empty.")
        def MuTaTe(rEcOrD):
            for iTeM in rEcOrD["accounts"]:
                if iTeM["id"]==aCcOuNtId:iTeM["name"]=nEwNaMe;return True
            return False
        return self.Db.UpDaTeUsEr(uSeRId,MuTaTe)
    def CoDeS(self,uSeRId,NoW=None):
        sTaMp=time.time() if NoW is None else NoW;vIeWs=[]
        for aCcOuNt in self.Db.ReAdUsEr(uSeRId)["accounts"]:cOdE,rEmAiNiNg=CuRrEnTCoDe(aCcOuNt,sTaMp);vIeW=PuBlIcViEw(aCcOuNt);vIeW.update(code=cOdE,display=FoRmAtCoDe(cOdE),remaining=rEmAiNiNg,expires=int(sTaMp)+rEmAiNiNg);vIeWs.append(vIeW)
        return vIeWs
    def CoDeFoR(self,uSeRId,aCcOuNtId):
        for vIeW in self.CoDeS(uSeRId):
            if vIeW["id"]==aCcOuNtId:return vIeW
        return None
    def ShOwCoDeS(self,uSeRId):return bool(self.Db.ReAdUsEr(uSeRId)["settings"].get("show_codes",True))
    def ToGgLeShOwCoDeS(self,uSeRId):
        def MuTaTe(rEcOrD):rEcOrD["settings"]["show_codes"]=not rEcOrD["settings"].get("show_codes",True);return rEcOrD["settings"]["show_codes"]
        return self.Db.UpDaTeUsEr(uSeRId,MuTaTe)
