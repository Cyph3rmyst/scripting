#! /usr/bin/env python3

import os
import ftplib 
import argparse

# create an argument object
parser = argparse.ArgumentParser()

parser.add_argument("-host")
parser.add_argument("-user")
parser.add_argument("-passw")

args = parser.parse_args()

# create the ftp object

ftp_server = ftplib.FTP(host=args.host,user=args.user,passwd=args.passw)

# set the encoding 
ftp_server.encoding = "utf-8"

# try to display the current files in the directory

dirs = ftp_server.dir()

