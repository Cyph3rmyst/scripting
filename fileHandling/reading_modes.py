# how to open files and allow it after read to close
with open("WhatisFileHandling.md", "r") as f:
    contents = f.read()
    print(f"Filename: {f.name}")
    print(f"Mode: {f.mode}")
    print(contents)
