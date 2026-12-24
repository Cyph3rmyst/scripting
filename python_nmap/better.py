import nmap
from colorama import Fore, init,Back,Style

# can be improved via multithreading to make it faster
init()

# set target
target = "127.0.0.1"
ports = [21, 22, 23, 25, 53, 80, 143]

# call the scanner function

scanner = nmap.PortScanner()

# scan the target

for i in ports:
    resp = scanner.scan(target, str(i), arguments="-sV")

    port_info = resp["scan"][target]["tcp"][i]

    state = port_info["state"]
    version = port_info["version"]
    service = port_info["product"]
    info = port_info["extrainfo"]

    if state == "open":
        print(Fore.BLUE + f"Port {i} : {state}")
        print(f"  Service: {service}")
        print(f"  Info: {info}")
        print(f"  Version: {version} \n\n")
    else:
        print(Fore.BLACK  + Back.GREEN + f"  Port {i} is {state}")
