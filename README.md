# proxy-list-validator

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


