## what is samba?

its a free open-source reimplemntation of smb prootocol.s
And smb protocol is used primarily to give shared acces to "files",printers and serial ports between nodes on a network.
Its the core networking protocol used in Microsft windows for file sharing and print sharing.

## what problem does samba solve?

So windows use smb and Linux/Unix use NFS,now samba is the bridge between the two.

## role

Samba will make linux system appear to a windows system like a fellow smb client.

## key use cases

- Cross platform file sharing -- from linux to windows and vice versa
- Print services -- a windows system can print with a printer attachd to a linux server
- Domain services -- samba can act as PDC or a member in AD environment
- Home directory Services -- allows you access home directory as a netwrok share when you access it via a windows client
