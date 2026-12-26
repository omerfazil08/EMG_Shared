"""Offline review packets. Named sign-off and content checks, not proof of identity."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import secrets
import sys

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ROOT / "contributions"
KINDS = ("review", "proposal", "measurement", "decision", "correction")


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def folder(r):
    check(re.fullmatch(r"R[0-9]{3,}", r), "Bad revision ID")
    path = ROOT / "revisions" / r
    check(path.is_dir() and not path.is_symlink(), "Missing revision " + r)
    return path


def current():
    return folder((ROOT / "CURRENT.txt").read_text(encoding="utf-8-sig").strip()).name


def slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")[:32] or "author"


def single(s):
    check(isinstance(s,str) and s.strip() and len(s.splitlines()) == 1 and "|" not in s,
          "Use one nonempty line without a vertical bar")
    return s.strip()


def new(args):
    stamp = now()
    key = stamp.replace("-","").replace(":","") + "-" + slug(args.author) + "-" + secrets.token_hex(3)
    meta = dict(id=key, author=single(args.author), model=single(args.model), kind=args.kind,
                title=single(args.title), created_utc=stamp, base=current())
    p = HISTORY / key
    p.mkdir()
    body = (ROOT / "templates/REPORT.md").read_text(encoding="utf-8")
    body = body[body.index("- Related contribution"):body.index("Signed-off-by:")]
    head = "# {title}\n\n- {id} | base {base}\n- {author} | {model}\n- {created_utc} | {kind}\n".format(**meta)
    (p/"REPORT.md").write_text(head + body.rstrip() + "\n",encoding="utf-8")
    (p/"entry.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(key)


def dig(p):
    check(not p.is_symlink() and ROOT in p.resolve().parents,"External or linked file")
    h = hashlib.sha256()
    with p.open("rb") as stream:
        for block in iter(lambda: stream.read(65536),b""):
            h.update(block)
    return h.hexdigest()


def tree(p):
    check(p.is_dir() and not p.is_symlink() and ROOT in p.resolve().parents,"Bad directory")
    for f in sorted(p.rglob("*")):
        check(not f.is_symlink() and ROOT in f.resolve().parents,"Linked or external item")
        if f.is_file() and f.name not in (".DS_Store","Thumbs.db") and "__pycache__" not in f.parts:
            yield f


def inventory(p,m):
    files = [q for q in tree(p) if q != p/"receipt.json"]
    if m.get("release"):
        check(m.get("kind")=="decision","Only a decision can record a release")
        release=folder(m["release"])
        # Ignore only LTspice scratch files beside a corresponding deck in a release.
        for q in tree(release):
            if q.suffix.lower() in (".log", ".net", ".raw", ".fft"):
                stem=q.name.split(".")[0]
                if any((q.parent/(stem+ext)).is_file() for ext in (".asc",".cir")):
                    continue
            files.append(q)
    if m.get("initial"):
        files.extend([ROOT/"README.md", ROOT/"AGENTS.md", ROOT/"tools"/"handoff.py"])
        for name in ("templates","references"):
            files.extend(tree(ROOT/name))
    return {f.relative_to(ROOT).as_posix():dig(f) for f in files}


def sign(args):
    check(re.fullmatch(r"[A-Za-z0-9_-]+",args.id),"Bad ID")
    p=HISTORY/args.id
    check(p.is_dir() and not p.is_symlink(),"Missing contribution")
    check(not (p/"receipt.json").exists(),"Already signed. Create a correction.")
    draft=p/"entry.json"
    report=p/"REPORT.md"
    check(not draft.is_symlink() and not report.is_symlink(),"Linked input")
    m=json.loads(draft.read_text(encoding="utf-8"))
    check(m["author"]==args.author.strip() and m["id"]==p.name,"Author or ID mismatch")
    if args.release:
        check(m["kind"]=="decision" and m["base"]==current(),"Need a decision on the current base")
        folder(args.release)
        for old in HISTORY.glob("*/receipt.json"):
            check(json.loads(old.read_text(encoding="utf-8")).get("release")!=args.release,"Already released")
        m["release"]=args.release
    if args.initial:
        check(args.release and not list(HISTORY.glob("*/receipt.json")),"Only for the first release")
        m["initial"]=True
    m["signed_utc"]=now()
    m["signoff"]="Signed-off-by: {author} | {model} | {signed_utc} | {id}".format(**m)
    text=report.read_text(encoding="utf-8-sig").rstrip()
    check(text and "State the primary decision, uncertainty" not in text,"Complete the report first")
    if "\nSigned-off-by:" in text:
        text=text.rsplit("\nSigned-off-by:",1)[0].rstrip()
    inventory(p,m)
    report.write_text(text+"\n\n"+m["signoff"]+"\n",encoding="utf-8")
    m["sha256"]=inventory(p,m)
    with (p/"receipt.json").open("x",encoding="utf-8") as out:
        json.dump(m,out,ensure_ascii=False,indent=2,sort_keys=True)
        out.write("\n")
    print(m["signoff"])


def scan(verify):
    active=current()
    problems=[]
    releases=set()
    print("Current bench revision",active)
    for p in sorted(HISTORY.iterdir()):
        if not p.is_dir():
            continue
        try:
            receipt=p/"receipt.json"
            check(not p.is_symlink() and not receipt.is_symlink(),"Linked folder or receipt")
            if not receipt.exists():
                print("DRAFT / UNVERIFIED",p.name)
                if verify:problems.append(p.name+" has no receipt")
                continue
            m=json.loads(receipt.read_text(encoding="utf-8"))
            check(p.name==m["id"],"ID mismatch")
            folder(m["base"])
            print("{id}  {kind}  {base}  {author} ({model})  {title}".format(**m))
            if m.get("release"):
                check(m["release"] not in releases,"Duplicate release")
                releases.add(m["release"])
            if verify:
                names=inventory(p,m)
                expected=m["sha256"]
                changed=sorted(k for k in set(expected)|set(names) if expected.get(k)!=names.get(k))
                check(not changed,"File changes: "+", ".join(changed))
                orig=json.loads((p/"entry.json").read_text(encoding="utf-8"))
                check(all(orig[k]==m[k] for k in ("id","title","base","author","model","kind","created_utc")),"Metadata changed")
                signoff="Signed-off-by: {author} | {model} | {signed_utc} | {id}".format(**m)
                check(m["signoff"]==signoff and (p/"REPORT.md").read_text(encoding="utf-8").rstrip().endswith(signoff),"Bad sign-off")
                print("  OK",len(names),"files")
        except (KeyError,ValueError,TypeError,OSError) as e:
            problems.append(p.name+" "+str(e))
    if active not in releases:problems.append("Current revision lacks a release receipt")
    check(not problems,"\n".join(problems))


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    sub=cli.add_subparsers(dest="method",required=True)
    n=sub.add_parser("new")
    for k in ("author","model","title"):
        n.add_argument("--"+k,required=True)
    n.add_argument("--kind",required=True,choices=KINDS)
    s=sub.add_parser("sign")
    s.add_argument("id")
    s.add_argument("--author",required=True)
    s.add_argument("--release")
    s.add_argument("--initial",action="store_true",help=argparse.SUPPRESS)
    sub.add_parser("verify")
    sub.add_parser("log")
    args=cli.parse_args()
    if args.method=="new":new(args)
    elif args.method=="sign":sign(args)
    else:scan(args.method=="verify")


if __name__=="__main__":
    try:
        main()
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print("CHECK:",exc,file=sys.stderr)
        sys.exit(1)
