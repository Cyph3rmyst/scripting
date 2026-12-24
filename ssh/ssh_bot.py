# still not what am looking for,can we get a persisten shell to access ssh
import getpass

from fabric import Config, Connection

# request for password
passwd = getpass.getpass("Enter your root password: ")

configure = Config(overrides={"sudo": {"password": passwd}})

# setup the ssh server
conn = Connection("192.168.56.105", user="root", config=configure)

conn.run("whoami")

conn.run("ls -la")

"""Type 2"""
result = conn.run("whoami", hide=True)
print(result.stdout)
