# proxy-list-validator

A python tool I built to learn how proxy servers work and function, how requests are routed through them and how simultaneous threads work.

## Proxy scraper and checker.
+ Program that scrapes proxies using public sources, (HTTP,HTTPS,SOCKS4,SOCKS5).
+ Validates working proxies and checks to see if they hide your ip address and are secure.
+ Speeds of up to 200 proxies/second with concurrent.futures.
+ Time elapsed, proxies per second count and a checker finish ETA which uses the proxies/second.
+ Fully open source.

## Libraries used
+ Requests and Requests[socks] to send requests using the proxies to check their validity.
+ Concurrent.futures to check multiple proxies at once and reach high speeds (upto 200 proxies/second).
+ OS and Time for CLI interface and calculating proxy speeds and elapsed time.
+ JSON to save and load config files.

## What i learned
+ How requests route through proxies.
+ The use cases of different proxy and web protocols.
+ Simultaneous threads with Concurrent.futures
+ File handling in more depth (I already had some knowledge from earlier projects)
+ How to create configs with JSON
+ How to build a functioning CLI tool in more depth

## Performance
On my machine and network connection the checker can process upto 200 proxies per second depending on protocol, timeout and threading.

## Improvements for the future
+ Switch to argparse and CLI
+ Header checks
+ Add logging system
+ Cleaner code separated into files (in progress)
+ Add benchmark tests



## Disclaimers and important notices:
### This project is for learning and experimenting only, I do not condone any misuse of this project such as ban evading and other illicit activities.
### This tool only compares the difference between your original ip and your ip provided by the endpoint whilst routed through the proxy, this is a basic check and not a full anonymity check.


