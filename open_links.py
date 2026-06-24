#!/usr/bin/env python3
"""
Bulk Link Opener
Read URLs from links.txt (one per line) and open each in a new browser tab.
Optional delay between openings to avoid overwhelming the browser.
"""
import webbrowser
import sys
import time

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Open URLs from a file in new browser tabs.")
    parser.add_argument("file", nargs="?", default="links.txt", help="File containing URLs (one per line). Default: links.txt")
    parser.add_argument("-d", "--delay", type=float, default=0.5, help="Delay in seconds between opening tabs (default: 0.5). Set 0 for no delay.")
    args = parser.parse_args()

    try:
        with open(args.file, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"File {args.file} not found.", file=sys.stderr)
        sys.exit(1)
    if not urls:
        print("No URLs found in file.", file=sys.stderr)
        sys.exit(1)

    print(f"Opening {len(urls)} URLs from '{args.file}' with {args.delay}s delay...")
    for i, url in enumerate(urls, 1):
        webbrowser.open_new_tab(url)
        if args.delay > 0 and i < len(urls):
            time.sleep(args.delay)
    print("Done.")

if __name__ == "__main__":
    main()
