# take a range oof port numbers and print the state of those ports
# you can also add banner grabbing to it to know the service running
# you must also have nmap installed in your system
import nmap

# take the range of ports to scan
ports = [
    21,
    22,
    25,
    53,
    80,
    143,
    389,
]

target = "127.0.0.1"

# call the scanner object
scanner = nmap.PortScanner()

# perform the scanning
resp = scanner.scan(target, str(ports))

for i in ports:  # use a for loop t go through the list
    resp = scanner.scan(target, str(i))  # the scan port must be turned to string
    # print(resp)
    resp = resp["scan"][target]["tcp"][i]["state"]
    results = f" port {i} is {resp}"
    print(results)
