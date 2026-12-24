#! /usr/bin/env python3

import argparse


# create an argument object
parser = argparse.ArgumentParser()

parser.add_argument("-fname")
parser.add_argument("-role")

args = parser.parse_args()


print(f" Hello world this is {args.fname} and am learning {args.role}")
