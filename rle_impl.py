#!/usr/bin/env python3
"""Run-Length Encoding compression."""
import sys

def encode(data):
    if not data: return []
    result=[]; count=1; prev=data[0]
    for ch in data[1:]:
        if ch==prev and count<255: count+=1
        else: result.append((count,prev)); count=1; prev=ch
    result.append((count,prev))
    return result

def decode(encoded):
    return "".join(ch*count for count,ch in encoded)

def encode_bytes(data):
    encoded=encode(data)
    result=bytearray()
    for count,ch in encoded:
        result.append(count)
        result.append(ord(ch) if isinstance(ch,str) else ch)
    return bytes(result)

if __name__ == "__main__":
    tests=["AAABBBCCCCDDDEEE","ABCDEF","AAAAAAAAAAAAAAA","Hello World"]
    for text in tests:
        enc=encode(text); dec=decode(enc)
        ratio=sum(2 for _ in enc)/(len(text))*100
        print(f"  '{text:20s}' -> {enc[:5]}{'...' if len(enc)>5 else ''} ratio={ratio:.0f}% match={text==dec}")
