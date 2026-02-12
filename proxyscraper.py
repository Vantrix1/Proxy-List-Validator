import requests
from requests import get
import time
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import ipaddress



config_path = "config.json"
workingproxies = []
anomyousnworking = []
proxiesscraped = 0
proxieschecked = 0

#Github repo links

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

socks4_1="https://raw.githubusercontent.com/TheSpeedX/SOCKS-List/master/socks4.txt"
socks4_2="https://raw.githubusercontent.com/proxifly/free-proxy-list/refs/heads/main/proxies/protocols/socks4/data.txt"
socks4_3="https://raw.githubusercontent.com/monosans/proxy-list/refs/heads/main/proxies/socks4.txt"
socks4_4="https://raw.githubusercontent.com/officialputuid/KangProxy/refs/heads/KangProxy/socks4/socks4.txt"
socks4_5="https://raw.githubusercontent.com/vakhov/fresh-proxy-list/refs/heads/master/socks4.txt"
socks4_6="https://raw.githubusercontent.com/iplocate/free-proxy-list/refs/heads/main/protocols/socks4.txt"

socks5_1 = "https://raw.githubusercontent.com/TheSpeedX/SOCKS-List/master/socks5.txt"
socks5_2="https://raw.githubusercontent.com/proxifly/free-proxy-list/refs/heads/main/proxies/protocols/socks5/data.txt"
socks5_3="https://raw.githubusercontent.com/monosans/proxy-list/refs/heads/main/proxies/socks5.txt"
socks5_4="https://raw.githubusercontent.com/officialputuid/KangProxy/refs/heads/KangProxy/socks5/socks5.txt"
socks5_5="https://raw.githubusercontent.com/vakhov/fresh-proxy-list/refs/heads/master/socks5.txt"
socks5_6="https://raw.githubusercontent.com/iplocate/free-proxy-list/refs/heads/main/protocols/socks5.txt"



defaultconfig = {
    "threads": 50,
    "usersettimeout": 12,
    "scraped_proxies_file": "scraped.txt",
    "http_out_file": "http.txt",
    "https_out_file": "https.txt",
    "socks4_out_file": "socks4.txt",
    "socks5_out_file": "socks5.txt",

    "check_proxy_path": "check.txt",
    "http_check_file": "http.txt",
    "https_check_file": "https.txt",
    "socks4_check_file": "socks4.txt",
    "socks5_check_file": "socks5.txt",

    "working_proxy_path": "working_proxies.txt",
    "anonymous_proxy_path": "anonymous_proxies.txt",
}

def load_config(path=config_path):
    if not os.path.exists(path):
        save_config(defaultconfig,path)
    
    with open(path,"r") as f:
        data=json.load(f)

    conf = defaultconfig.copy()
    conf.update(data)
    return conf

def save_config(conf,path=config_path):
    with open(path,"w") as f:
        json.dump(conf,f,indent=2)

conf = load_config()



def scrapeproxies():
    global proxiesscraped
    proxytypechoice = input("[1] HTTP\n[2] HTTPS\n[3] SOCKS4\n[4] SOCKS5")

    urlss =[]
    if proxytypechoice == "1":
        urlss = [http1,http2,http3,http4,http5,http6,http7,http8,http9,http10]
        conf["scraped_proxies_file"] = conf["http_out_file"]
        
    elif proxytypechoice == "2":
        urlss = [https1,https2,https3,https4]
        conf["scraped_proxies_file"] = conf["https_out_file"]

    elif proxytypechoice == "3":
        urlss = [socks4_1,socks4_2,socks4_3,socks4_4,socks4_5,socks4_6]
        conf["scraped_proxies_file"] = conf["socks4_out_file"]
    elif proxytypechoice == "4":
        urlss = [socks5_1,socks5_2,socks5_3,socks5_4,socks5_5,socks5_6]
        conf["scraped_proxies_file"] = conf["socks5_out_file"]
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
            elif proxy.startswith("socks4://"):
                proxy=proxy[len("socks4://"):]
            elif proxy.startswith("socks5://"):
                proxy=proxy[len("socks5://"):]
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
            

#Gets real ip to compare to ip proxies give, (determines anonymous/transparent)
s = requests.Session()
s.trust_env = False
realip = s.get("https://httpbin.org/ip", timeout=10).json()["origin"].split(",")[0].strip()

ses = requests.Session()
ses.trust_env=False

def proxycheck(proxy,mode,test_url):
    s = requests.Session()
    s.trust_env = False
    global proxieschecked
    proxy = proxy.strip()
    iponly = proxy.split(":")[0]


    
    try:
        #changes protocol to check based on mode selected:
        if mode == "http":
            proxies={"http": f"http://{proxy}"}
        elif mode == "https":
            proxies = {"http": f"http://{proxy}", "https": f"http://{proxy}"}
        elif mode == "socks4":
            proxies={"http": f"socks4a://{proxy}","https": f"socks4a://{proxy}"}
        elif mode == "socks5":
            proxies={"http": f"socks5h://{proxy}","https": f"socks5h://{proxy}"}

        r = ses.get(test_url,timeout=conf["usersettimeout"],proxies=proxies)
        
        proxieschecked+=1


        
        
    
        if r.status_code != 200:
            return proxy, False,False
        ip = r.json()["origin"].split(",")[0].strip()

        ipaddress.ip_address(ip)
        anonymous = ip != realip
        return proxy,True,anonymous
        
            #print("REAL IP:", realip)
            #print("proxyip:",ip)
        
            
    except requests.RequestException:
        proxieschecked+=1
        pass
    return proxy, False,False


def runcheckerthreads():
    checked=0
    save_every=500
    workingproxies.clear()
    anomyousnworking.clear()
    with open(conf["check_proxy_path"],"r") as f:
        print(f"Checking {conf['check_proxy_path']} against {test_url} using mode {mode}")
        proxies = [prox.strip() for prox in f.readlines()]
    with ThreadPoolExecutor(max_workers=conf["threads"]) as executor:
        futures = [executor.submit(proxycheck, proxy,mode,test_url) for proxy in proxies #creates multiple threads which check different proxies at once]
        start = time.perf_counter()
        for future in as_completed(futures): 
            proxy,works,anonymous=future.result()
            checked+=1
            elapsed = time.perf_counter() - start
            pps=checked/elapsed # calculates proxies checked per seconds using a timer set before the loop.
            if works:
                if not anonymous:
                    workingproxies.append(proxy)
                elif anonymous:
                    anomyousnworking.append(proxy)
            if checked % save_every==0:
                with open(conf["working_proxy_path"],"w") as f:
                    for proxy in workingproxies:
                        f.write(proxy+"\n")
                with open(conf["anonymous_proxy_path"],"w") as f:
                    for proxy in anomyousnworking:
                        f.write(proxy+"\n")
            print(f"Total: {checked} Transparent: {len(workingproxies)} Anonymous: {len(anomyousnworking)} PPS: {pps:.0f}s",end="\r")
    #print(f"Total: {proxieschecked} Transparent: {len(workingproxies)} Anonymous: {len(anomyousnworking)}",end="\r")

                        
def editconf():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Config Editor")
        print("[1] Checker threads:", conf["threads"])
        print("[2] Checker timeout:", conf["usersettimeout"])
        print("[3] Scraped http file:", conf["http_out_file"])
        print("[4] Scraped https file:", conf["https_out_file"])
        print("[5] Scraped mixed proxy file:", conf["mixed_out_file"])
        print("[6] Check http file:", conf["http_check_file"])
        print("[7] Check https file:", conf["https_check_file"])
        print("[8] Check mixed proxy file:", conf["mixed_check_file"])
        print("[9] Working proxy save file", conf["working_proxy_path"])
        print("[10] Anonymous proxy save file", conf["anonymous_proxy_path"])
        print("[11] Back")
        confchoice = input()
        if confchoice=="1":
            conf["threads"] = int(input("Enter desired threads (recommended 50): "))
        elif confchoice=="2":
            conf["usersettimeout"] = int(input("Enter desired seconds before checker timeout (recommended 12): "))
        elif confchoice=="3":
            conf["http_out_file"] = str(input("Enter http scrape output file : "))
        elif confchoice=="4":
            conf["https_out_file"] = str(input("Enter https scrape output file : "))
        elif confchoice=="5":
            conf["socks4_out_file"] = str(input("Enter socks4 scrape output file : "))
        elif confchoice=="6":
            conf["socks5_out_file"] = str(input("Enter socks5 scrape output file : "))
        elif confchoice=="7":
            conf["http_check_file"] = str(input("Enter desired HTTP check file : "))
        elif confchoice=="8":
            conf["https_check_file"] = str(input("Enter desired HTTPS check file : "))
        elif confchoice=="9":
            conf["socks4_check_file"] = str(input("Enter desired socks4 check file : "))
        elif confchoice=="10":
            conf["socks5_check_file"] = str(input("Enter desired socks5 check file : "))
        elif confchoice=="11":
            conf["working_proxy_path"] = str(input("Enter desired working proxy save file : "))
        elif confchoice=="12":
            conf["anonymous_proxy_path"] = str(input("Enter desired anonymous proxy save file: "))

        elif confchoice=="13":
            break
        else: return

        save_config(conf)
        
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
    print("[3] Session Stats\n")
    print("[4] Configuration/Settings\n")

    choice1 = input("")
    if choice1 == "1":
        scrapeproxies()

        
    elif choice1 == "2":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("[1] Check HTTP Proxylist\n")
        print("[2] Check HTTPS Proxylist\n")
        print("[3] Check SOCKS4 Proxylist\n")
        print("[4] Check SOCKS5 Proxylist\n")
        choice2 = input()
        if choice2 == "1":
            conf["check_proxy_path"] = conf["http_check_file"]
            save_config(conf)
            test_url = "http://httpbin.org/ip"
            mode = "http"
            runcheckerthreads()

        elif choice2 == "2":
            os.system('cls' if os.name == 'nt' else 'clear')
            conf["check_proxy_path"] = conf["https_check_file"]
            save_config(conf)
            test_url="https://httpbin.org/ip"
            mode = "https"
            runcheckerthreads()

        elif choice2 == "3":
            os.system('cls' if os.name == 'nt' else 'clear')
            conf["check_proxy_path"] = conf["socks4_check_file"]
            save_config(conf)
            test_url = "https://httpbin.org/ip"
            mode = "socks4"
            runcheckerthreads()
        elif choice2 == "4":
            os.system('cls' if os.name == 'nt' else 'clear')
            conf["check_proxy_path"] = conf["socks5_check_file"]
            save_config(conf)
            test_url = "https://httpbin.org/ip"
            mode = "socks5"
            runcheckerthreads()
        else:
            break



    elif choice1 == "3":
        os.system('cls' if os.name == 'nt' else 'clear')
        try:
            print(f"You have scraped: {proxiesscraped} proxies")
            print(f"You have checked: {proxieschecked} proxies")
            time.sleep(3)

        except Exception as e:
            print(e)
            time.sleep(2)
            break

    elif choice1 == "4":
        editconf()
    else:
        break

        






