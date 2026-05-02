import argparse
import random
import sys
from .tricks import load_tricks, search, show


def main(argv=None):
    parser = argparse.ArgumentParser(prog="arcade", description="Useful Git tricks.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="List all tricks")
    s = sub.add_parser("search", help="Search tricks by keyword")
    s.add_argument("query")
    sh = sub.add_parser("show", help="Show a trick by slug")
    sh.add_argument("slug")
    sub.add_parser("random", help="Show a random trick")

    args = parser.parse_args(argv)
    tricks = load_tricks()

    if args.cmd == "list":
        for t in tricks:
            print(f"  {t['slug']:<20}  {t['title']}")
    elif args.cmd == "search":
        for t in search(tricks, args.query):
            print(f"  {t['slug']:<20}  {t['title']}")
    elif args.cmd == "show":
        t = show(tricks, args.slug)
        if not t:
            print(f"No trick named {args.slug!r}", file=sys.stderr)
            sys.exit(1)
        print(f"# {t['title']}\n\n{t['body']}\n\n  $ {t['command']}")
    elif args.cmd == "random":
        t = random.choice(tricks)
        print(f"# {t['title']}\n\n{t['body']}\n\n  $ {t['command']}")


if __name__ == "__main__":
    main()
