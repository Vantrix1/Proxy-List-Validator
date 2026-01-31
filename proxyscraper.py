import requests
from requests import get
import time
from bs4 import BeautifulSoup
import threading
import os
import tkinter as tk
from tkinter import filedialog
from concurrent.futures import ThreadPoolExecutor, as_completed
import sys
import urllib3
import json
import re
import ipaddress
IP_RE = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


config_path = "config.json"
workingproxies = []
anomyousnworking = []
root = tk.Tk()
root.withdraw()
proxiesscraped = 0
proxieschecked = 0

http1 = "https://raw.githubusercontent.com/TheSpeedX/SOCKS-List/master/http.txt"

http2 = "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt"
http3 = "https://raw.githubusercontent.com/proxifly/free-proxy-list/refs/heads/main/proxies/protocols/http/data.txt"
http4 = "https://github.com/zloi-user/hideip.me/raw/refs/heads/master/http.txt"
http5 = "https://raw.githubusercontent.com/vakhov/fresh-proxy-list/refs/heads/master/http.txt"
http6 = "https://raw.githubusercontent.com/monosans/proxy-list/refs/heads/main/proxies/http.txt"
http7 = "https://raw.githubusercontent.com/ErcinDedeoglu/proxies/refs/heads/main/proxies/http.txt"
http8 = "https://raw.githubusercontent.com/Zaeem20/FREE_PROXIES_LIST/refs/heads/master/http.txt"
http9 = "https://raw.githubusercontent.com/Vann-Dev/proxy-list/refs/heads/main/proxies/http.txt"
http10 = "https://api.proxyscrape.com/v4/free-proxy-list/get?request=display_proxies&protocol=http&proxy_format=ipport&format=text&anonymity=Elite,Anonymous&timeout=20000"
https1 = "https://github.com/zloi-user/hideip.me/raw/refs/heads/master/https.txt"
https2 = "https://raw.githubusercontent.com/ErcinDedeoglu/proxies/refs/heads/main/proxies/https.txt"
https3 = "https://raw.githubusercontent.com/Zaeem20/FREE_PROXIES_LIST/refs/heads/master/https.txt"
https4 = "https://raw.githubusercontent.com/Vann-Dev/proxy-list/refs/heads/main/proxies/https.txt"



defaultconfig = {
    "threads": 10,
    "usersettimeout": 12,
    "scraped_proxies_file": "scraped.txt",
    "check_proxy_path": "scraped.txt",
    "working_proxy_path": "working_proxies.txt",
    "anonymous_proxy_path": "anonymous_proxies.txt",
}

def load_config(path=config_path):
    if not os.path.exists(config_path):
        save_config(defaultconfig,config_path)
    
    with open(config_path,"r") as f:
        data=json.load(f)

    conf = defaultconfig.copy()
    conf.update(data)
    return conf

def save_config(conf,path=config_path):
    with open(config_path,"w") as f:
        json.dump(conf,f,indent=2)

conf = load_config()



def scrapeproxies():
    global proxiesscraped
    proxytypechoice = input("[1] HTTP\n[2] HTTPS\n[3] Both")

    urlss =[]
    if proxytypechoice == "1":
        urlss = [http1,http2,http3,http4,http5,http6,http7,http8,http9]
    elif proxytypechoice == "2":
        urlss = [https1,https2,https3,https4]
    elif proxytypechoice == "3":
        urlss = [http1,http2,http3,http4,http5,http6,http7,http8,http9,https1,https2,https3,https4]
    else:
        scrapeproxies()
    
    
    with open(conf["scraped_proxies_file"],"w") as f:
        f.write("")
    for urls in urlss:

        response = requests.get(urls)
        text = response.text
        with open(conf["scraped_proxies_file"],"a") as f:
            
            f.write(text)
            
            text = text.splitlines()
            print(f"Pulled",len(text),"http proxies from",urls)

    with open(conf["scraped_proxies_file"],"r") as f:
        httplines=f.readlines()
        rawprox = set(httplines)
        print("removing duplicate proxies")
        cleanproxies=set()
        for proxy in rawprox:
            proxy = proxy.strip()
            if not proxy:
                continue
            if proxy.startswith("http://"):
               proxy = proxy[len("http://"):] 
            elif proxy.startswith("https://"):
                 proxy = proxy[len("https://"):]

            splitproxy = proxy.split(":")
            if len(splitproxy)>=2:
                ip=splitproxy[0]
                port=splitproxy[1]
                cleanproxies.add(f"{ip}:{port}")
            elif len(splitproxy)<2:
                continue
            else:
                pass

        

    with open(conf["scraped_proxies_file"],"w") as f:
        for proxy in cleanproxies:
            f.write(proxy+"\n")
            proxiesscraped += 1
            

s = requests.Session()
s.trust_env = False
realip = s.get("https://httpbin.org/ip", timeout=10).json()["origin"].split(",")[0].strip()



def proxycheck(proxy):
    
    global proxieschecked
    proxy = proxy.strip()
    iponly = proxy.split(":")[0]

    
    try:
        ses = requests.Session()
        ses.trust_env=False
        r = ses.get("https://httpbin.org/ip",timeout=conf["usersettimeout"],proxies={"http": f"http://{proxy}", "https":f"http://{proxy}"})
        
        proxieschecked+=1

            #os.system('cls' if os.name == 'nt' else 'clear')
        
        

        if r.status_code == 200:
            ip = r.json()["origin"].split(",")[0].strip()
            ipaddress.ip_address(ip)
            anonymous = ip != realip
            print("REAL IP:", realip)
            print("proxyip:",ip)
            

            #print(proxy,anonymous)
            return proxy, True, anonymous
            
    except requests.RequestException:
        proxieschecked+=1
        pass
    return proxy, False,False





def runcheckerthreads():

    with open(conf["check_proxy_path"],"r") as f:
        proxies = [prox.strip() for prox in f.readlines()]
    with ThreadPoolExecutor(max_workers=conf["threads"]) as executor:
        futures = [executor.submit(proxycheck, proxy) for proxy in proxies]
        for future in as_completed(futures):
            proxy,works,anonymous=future.result()
            if works:
                if anonymous:
                    anomyousnworking.append(proxy)
                else:
                    workingproxies.append(proxy)
            print(f"Total: {proxieschecked} Transparent: {len(workingproxies)} Anonymous: {len(anomyousnworking)}",end="\r")
    with open(conf["working_proxy_path"],"w") as f:
        for proxy in workingproxies:
            f.write(proxy+"\n")
    with open(conf["anonymous_proxy_path"],"w") as f:
        for proxy in anomyousnworking:
            f.write(proxy+"\n")
    print(f"Total: {proxieschecked} Transparent: {len(workingproxies)} Anonymous: {len(anomyousnworking)}",end="\r")
                        
        
        
while True:
    
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""
██████╗░██████╗░░█████╗░██╗░░██╗██╗░░░██╗  ████████╗░█████╗░░█████╗░██╗░░░░░
██╔══██╗██╔══██╗██╔══██╗╚██╗██╔╝╚██╗░██╔╝  ╚══██╔══╝██╔══██╗██╔══██╗██║░░░░░
██████╔╝██████╔╝██║░░██║░╚███╔╝░░╚████╔╝░  ░░░██║░░░██║░░██║██║░░██║██║░░░░░
██╔═══╝░██╔══██╗██║░░██║░██╔██╗░░░╚██╔╝░░  ░░░██║░░░██║░░██║██║░░██║██║░░░░░
██║░░░░░██║░░██║╚█████╔╝██╔╝╚██╗░░░██║░░░  ░░░██║░░░╚█████╔╝╚█████╔╝███████╗
╚═╝░░░░░╚═╝░░╚═╝░╚════╝░╚═╝░░╚═╝░░░╚═╝░░░  ░░░╚═╝░░░░╚════╝░░╚════╝░╚══════╝""")
    time.sleep(0.5)
    print("[1] Scrape Proxies\n")
    print("[2] Check Proxies\n")
    print("[3] Session Stats")
    print("[4] Configuration/Settings")

    choice1 = input("")
    if choice1 == "1":
        scrapeproxies()

        
    elif choice1 == "2":
        choice2 = input("[1] Check HTTP Proxylist\n")
        if choice2 == "1":
            runcheckerthreads()
        #elif choice2 == "2":
        #    runcheckerthreads()

    elif choice1 == "3":
        try:
            print(f"You have scraped: {proxiesscraped} proxies")
            print(f"You have checked: {proxieschecked} proxies")
            time.sleep(5)

        except Exception as e:
            print(e)
            time.sleep(2)
            break


        


            #chunkproxies(proxylist,proxiesperfile)

    elif choice1 == "4":
        print("")



#chunkamount = chunkproxies()
#startproxycheck(chunkamount)
#runcheckerthreads()