import re, sys, io

def load(pid):
    p = f"D:/Agent/WorkBuddy/Research/data/fulltext/{pid}.txt"
    t = open(p, encoding="utf-8", errors="ignore").read()
    lines = [l for l in t.splitlines() if not l.startswith("# ")]
    t = "\n".join(lines)
    # drop html nav boilerplate up to the second title occurrence
    t = re.sub(r"\s+", " ", t)
    return t

def para(t, start, n=2600):
    i = t.find(start)
    if i < 0:
        return ""
    return t[i:i+n]

if __name__ == "__main__":
    mode = sys.argv[1]
    pid = sys.argv[2]
    t = load(pid)
    if mode == "abs":
        i = t.find("Abstract", t.find("arXiv:"))
        print(t[i:i + (int(sys.argv[3]) if len(sys.argv) > 3 else 2800)])
    elif mode == "con":
        i = t.rfind("Conclusion")
        print(t[max(0, i-200):i+2200])
    elif mode == "grep":
        pat = sys.argv[3]
        n = int(sys.argv[4]) if len(sys.argv) > 4 else 300
        for m in list(re.finditer(pat, t))[:6]:
            print("---", t[max(0, m.start()-250):m.start()+n])
