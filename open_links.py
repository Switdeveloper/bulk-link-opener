#!/usr/bin/env python3
"""
Bulk Link Opener
Read URLs from links.txt (one per line) and open each in a new browser tab.
"""
import webbrowser
import sys

def main():
    input_file = "links.txt"
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    try:
        with open(input_file, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"File {input_file} not found.", file=sys.stderr)
        sys.exit(1)
    if not urls:
        print("No URLs found in file.", file=sys.stderr)
        sys.exit(1)
    print(f"Opening {len(urls)} URLs...")
    for url in urls:
        webbrowser.open_new_tab(url)
    print("Done.")

if __name__ == "__main__":
    main()
