import argparse

parser = argparse.ArgumentParser()

parser.add_argument("fname")

parser.add_argument("sname")


args = parser.parse_args()

print(f"My name is {args.fname} {args.sname}")
