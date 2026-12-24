import nmap

port = 22
target = "127.0.0.1"

# 192.168.56.103

scanner = nmap.PortScanner()

resp = scanner.scan(target, str(port))

resp = resp["scan"][target]["tcp"][port]["state"]

print(f"Port {port } is {resp}")


    """
        print(f"Port {i} : {state}")
    print(f"  Service: {service}")
    print(f"  Info: {info}")
    print(f"  Version: {version} ")

    """