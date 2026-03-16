#!/usr/bin/env python3
"""Caesar cipher with brute-force cracking."""
import argparse
def shift(text,n):
    r=[]
    for c in text:
        if c.isalpha():
            base=65 if c.isupper() else 97
            r.append(chr((ord(c)-base+n)%26+base))
        else: r.append(c)
    return "".join(r)
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("encrypt");a.add_argument("text");a.add_argument("-n",type=int,default=13)
    a=sub.add_parser("decrypt");a.add_argument("text");a.add_argument("-n",type=int,default=13)
    a=sub.add_parser("crack");a.add_argument("text")
    args=p.parse_args()
    if args.cmd=="encrypt": print(shift(args.text,args.n))
    elif args.cmd=="decrypt": print(shift(args.text,-args.n))
    elif args.cmd=="crack":
        for i in range(26): print(f"  ROT-{i:2d}: {shift(args.text,-i)}")
if __name__=="__main__": main()
