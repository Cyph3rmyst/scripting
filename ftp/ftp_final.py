"""_summary_
- Import necessary modules
- create target object and its argument parser
- create a help menu if its /upload or /download
- define a function for /upload
- define a function for /download
- allow choosing the functions to execute
"""

import argparse
import ftplib

# create a parser
parser = argparse.ArgumentParser()

parser.add_argument("-host")
parser.add_argument("-username")
parser.add_argument("-passwd")

# parser those args
args = parser.parse_args()

hostname = args.host
username = args.username
password = args.passwd


