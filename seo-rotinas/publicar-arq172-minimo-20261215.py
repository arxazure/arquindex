#!/usr/bin/env python3
import ftplib,hashlib,html,io,json,os,posixpath,re,ssl,time
from datetime import datetime,timezone
import requests
from bs4 import BeautifulSoup

ID="ARQ-172"
HOSTNAME="digitalizaca.arquindex.com.br"
URL="https://digitalizaca.arquindex.com.br/"
STAMP=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
H1="Checklist para orçamento de digitalização de documentos"
ROBOTS="index,follow,max-image-preview:large"

def get(ftp,path):
    out=bytearray(); ftp.retrbinary("RETR "+path,out.extend); return bytes(out)
def exists(ftp,path):
    try: ftp.size(path); return True
    except ftplib.all_errors: return False
def mkdirs(ftp,path):
    old=ftp.pwd(); ftp.cwd("/")
    try:
        for part in path.strip("/").split("/"):
            if not part: continue
            try: ftp.mkd(part)
            except ftplib.error_perm as exc:
                if not str(exc).startswith("550"): raise
            ftp.cwd(part)
    finally: ftp.cwd(old)
def candidates(host):
    slug=host.split(".")[0]
    return ["/public_html/subdominios/"+host,"/public_html/"+host,"/subdominios/"+host,"/"+host,
            "/public_html/subdominios/"+slug,"/public_html/"+slug,"/subdominios/"+slug,"/"+slug]
def locate(ftp,host,name):
    for root in candidates(host):
        if exists(ftp,posixpath.join(root,name)): return root
    raise RuntimeError("TARGET_NOT_FOUND "+host+"/"+name)
def put_verified(ftp,path,data):
    tmp=path+".upload-"+STAMP
    ftp.storbinary("STOR "+tmp,io.BytesIO(data))
    if get(ftp,tmp)!=data: raise RuntimeError("TEMP_MISMATCH "+path)
    if exists(ftp,path): ftp.delete(path)
    ftp.rename(tmp,path)
    if get(ftp,path)!=data: raise RuntimeError("FINAL_MISMATCH "+path)
def public(url):
    r=requests.get(url,params={"verify":STAMP},timeout=45,headers={"User-Agent":"ArquindexSEO/1.2","Cache-Control":"no-cache"})
    return r.status_code,r.content

password=os.environ.get("FTP_PASSWORD")
if not password: raise RuntimeError("FTP_PASSWORD_MISSING")
connect_host=(os.environ.get("FTP_IP") or "177.234.150.42").strip()
user=(os.environ.get("FTP_USER") or "arquind2").strip()
ctx=ssl.create_default_context(); ctx.minimum_version=ssl.TLSVersion.TLSv1_2
with ftplib.FTP_TLS(timeout=70,context=ctx) as ftp:
    ftp.connect(connect_host,21)
    if ftp.sock.getpeername()[0]!=connect_host: raise RuntimeError("SERVER_IP_CHANGED")
    ftp.host="h59.servidorhh.com"
    ftp.auth(); ftp.login(user,password); ftp.prot_p(); ftp.set_pasv(True)
    root=locate(ftp,HOSTNAME,"index.html")
    page_path=posixpath.join(root,"index.html")
    robots_path=posixpath.join(root,"robots.txt")
    old_html=get(ftp,page_path)
    had_robots=exists(ftp,robots_path)
    old_robots=get(ftp,robots_path) if had_robots else None

    backup_root="/seo-backups/seo-arq172-minimo-"+STAMP
    mkdirs(ftp,backup_root)
    manifest={
      "id":ID,"target":page_path,"robots":robots_path,"created_at":STAMP,
      "html_sha256":hashlib.sha256(old_html).hexdigest(),
      "robots_existed":had_robots,
      "robots_sha256":hashlib.sha256(old_robots).hexdigest() if old_robots else None,
      "source_commit":os.environ.get("GITHUB_SHA","")
    }
    for name,data in [
      ("original.html",old_html),
      ("manifest.json",json.dumps(manifest,ensure_ascii=False,indent=2).encode()),
      (".htaccess",b"Options -Indexes\nRequire all denied\n")
    ]:
        put_verified(ftp,backup_root+"/"+name,data)
    if old_robots is not None: put_verified(ftp,backup_root+"/robots-original.txt",old_robots)
    print("BACKUP_VERIFIED",ID,backup_root,manifest["html_sha256"],flush=True)

    text=old_html.decode("utf-8","replace")
    text=re.sub(r'<link\b[^>]*\brel\s*=\s*["\'][^"\']*canonical[^"\']*["\'][^>]*>\s*',"",text,flags=re.I)
    text=re.sub(r"</head>",'<link rel="canonical" href="'+URL+'">\n</head>',text,count=1,flags=re.I)
    text=re.sub(r'<meta\b[^>]*\bname\s*=\s*["\']robots["\'][^>]*>\s*',"",text,flags=re.I)
    text=re.sub(r"</head>",'<meta name="robots" content="'+ROBOTS+'">\n</head>',text,count=1,flags=re.I)
    text,n=re.subn(r"<h1\b([^>]*)>\s*(?:<[^>]+>\s*)*</h1>",r"<h1\1>"+html.escape(H1)+"</h1>",text,count=1,flags=re.I|re.S)
    if n!=1: raise RuntimeError("EMPTY_H1_NOT_FOUND")
    new_html=text.encode("utf-8")
    robots_data=("User-agent: *\nAllow: /\nSitemap: "+URL+"sitemap.xml\n").encode()

    try:
        put_verified(ftp,page_path,new_html)
        put_verified(ftp,robots_path,robots_data)
        print("FTP_UPDATED_VERIFIED",ID,page_path,hashlib.sha256(new_html).hexdigest(),flush=True)
        print("ROBOTS_UPDATED_VERIFIED",ID,robots_path,hashlib.sha256(robots_data).hexdigest(),flush=True)
    except Exception:
        put_verified(ftp,page_path,old_html)
        if had_robots: put_verified(ftp,robots_path,old_robots)
        elif exists(ftp,robots_path): ftp.delete(robots_path)
        print("ROLLBACK_COMPLETED",ID,flush=True)
        raise

last=None
for attempt in range(5):
    try:
        status,body=public(URL)
        soup=BeautifulSoup(body,"html.parser")
        canonicals=[x.get("href") for x in soup.select('link[rel~="canonical"]')]
        h1s=[x.get_text(" ",strip=True) for x in soup.find_all("h1")]
        robots=soup.find("meta",attrs={"name":lambda x:x and x.lower()=="robots"})
        forms=len(soup.find_all("form"))
        if status!=200 or canonicals!=[URL] or h1s!=[H1] or not robots or robots.get("content")!=ROBOTS or forms<1:
            raise RuntimeError("PUBLIC_HTML_INVALID")
        print("PUBLIC_VERIFIED",ID,status,canonicals,h1s,forms,hashlib.sha256(body).hexdigest(),flush=True)
        last=None; break
    except Exception as exc:
        last=exc
        if attempt<4: time.sleep(10)
if last: raise last

r=requests.get(URL+"robots.txt",params={"verify":STAMP},timeout=30,headers={"Cache-Control":"no-cache"})
if r.status_code!=200 or "Sitemap: "+URL+"sitemap.xml" not in r.text: raise RuntimeError("ROBOTS_PUBLIC_INVALID")
s=requests.get(URL+"sitemap.xml",timeout=30)
if s.status_code!=200 or URL not in s.text: raise RuntimeError("SITEMAP_PUBLIC_INVALID")
print("DISCOVERY_VERIFIED",r.status_code,s.status_code,flush=True)
print("INDEXNOW_SKIPPED_NO_VALIDATED_KEY_FILE",flush=True)
