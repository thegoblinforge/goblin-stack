import argparse, sys
from . import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="tasks")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("title"); a.add_argument("-p", "--priority", type=int, default=1)
    d = sub.add_parser("done"); d.add_argument("id", type=int)
    r = sub.add_parser("rm"); r.add_argument("id", type=int)
    l = sub.add_parser("ls"); l.add_argument("--all", action="store_true")
    args = p.parse_args(argv)
    if args.cmd == "add":
        print(core.add(args.title, args.priority))
    elif args.cmd == "done":
        core.complete(args.id)
    elif args.cmd == "rm":
        core.remove(args.id)
    else:
        for t in core.list_tasks(args.all):
            print(f'{t["id"]}\t{"x" if t["done"] else " "}\t{t["priority"]}\t{t["title"]}')
    return 0

if __name__ == "__main__":
    sys.exit(main())
