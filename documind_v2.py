import argparse
import json
from document_reader import read_document
from document_analysis import analyze
from document_search import search
from document_report import save_report

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--find")
    parser.add_argument("--output")
    args = parser.parse_args()
    text = read_document(args.file)
    report = analyze(text)
    if args.find:
        report["matches"] = search(text,args.find)
    if args.output:
        save_report(report,args.output)
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
