import argparse

parser = argparse.ArgumentParser(description="A simple info record")

parser.add_argument("-f", "-fname", required=True, help="Your first name")

parser.add_argument("-s", "-sname", required=True, help="Your second name")

parser.add_argument("-a", "-age", required=True, help="Your age")

args = parser.parse_args()


print(f"This is {args.f} {args.s} aged {args.a} a hacker who started ")


"""
- import the argparser first 

- call the ArgumentParser

- create argument objects 

- add the argumnts to parser
"""
