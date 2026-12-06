"""Offline keyword extraction and sentence search."""
import argparse,re
from collections import Counter
from pathlib import Path
STOP=set("the a an and or of to in is it for on with as that this are be from by".split())
def keywords(text,limit=10):
    words=re.findall(r"[^\W\d_]+",text.lower())
    return Counter(w for w in words if len(w)>2 and w not in STOP).most_common(limit)
def search(text,query):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+",text) if query.casefold() in s.casefold()]
def read(path):
    p=Path(path)
    if p.suffix.lower()==".pdf":
        from pypdf import PdfReader
        return "\n".join(page.extract_text() or "" for page in PdfReader(p).pages)
    return p.read_text(encoding="utf-8")
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("document")
    parser.add_argument("--search")
    args=parser.parse_args()
    text=read(args.document)
    print("\n".join(search(text,args.search)) if args.search else "\n".join(f"{w}: {n}" for w,n in keywords(text)))
if __name__=="__main__": main()
