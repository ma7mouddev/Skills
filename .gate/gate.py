#!/usr/bin/env python3
"""Security gate. Usage: gate.py scan <skill_dir> | setup | hook (stdin JSON; exit 2 = block)."""
import hashlib, json, os, re, shlex, shutil, subprocess, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path

G = Path(__file__).resolve().parent
ROOT = G.parent
CACHE = G / "cache"
SS = ROOT / "05-security" / "SkillSpector"
VENV = G / "venv"
MAX_SCORE, BAD_SEV, MIN_AGE_DAYS = 50, {"HIGH", "CRITICAL"}, 30
SKIP = {".git", "node_modules", "__pycache__"}


# ---------- scan ----------
def dhash(d):
    h = hashlib.sha256()
    for p in sorted(Path(d).rglob("*")):
        if p.is_file() and not SKIP & set(p.parts):
            h.update(str(p.relative_to(d)).encode())
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


def sbin():
    exe = "skillspector.exe" if os.name == "nt" else "skillspector"
    sub = "Scripts" if os.name == "nt" else "bin"
    for c in (os.environ.get("SKILLSPECTOR_BIN"), str(VENV / sub / exe), shutil.which("skillspector")):
        if c and Path(c).exists():
            return c


def scan(d):
    d = Path(d).resolve()
    if not (d / "SKILL.md").exists():
        return f"ERROR no SKILL.md in {d}"
    f = CACHE / f"{dhash(d)}.txt"
    if f.exists():
        return f.read_text()
    b = sbin()
    if not b:
        return "ERROR skillspector not installed. User must run: python .gate/gate.py setup"
    r = subprocess.run([b, "scan", str(d), "--no-llm", "--format", "json", "--fail-on-incomplete"],
                       capture_output=True, text=True, timeout=300)
    try:
        j = json.loads(r.stdout)
        ra, iss = j["risk_assessment"], j.get("issues", [])
    except Exception:
        return f"ERROR scan failed rc={r.returncode} {(r.stderr or r.stdout).strip()[-160:]}"
    bad = [i for i in iss if str(i.get("severity", "")).upper() in BAD_SEV]
    ok = r.returncode == 0 and ra.get("score", 100) <= MAX_SCORE and not bad
    name = d.name
    if ok:
        out = f"PASS {name} score={ra.get('score')} findings={len(iss)}"
    else:
        top = "; ".join(f"{i.get('id')} {i.get('pattern')} @{(i.get('location') or {}).get('file', '')}:"
                        f"{(i.get('location') or {}).get('start_line', '')}" for i in (bad or iss)[:3])
        out = f"BLOCK {name} score={ra.get('score')} rc={r.returncode} top: {top}. Do not use this skill; tell the user."
    CACHE.mkdir(exist_ok=True)
    f.write_text(out)
    return out


def setup():
    subprocess.check_call([sys.executable, "-m", "venv", str(VENV)])
    py = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.check_call([str(py), "-m", "pip", "install", "-q", str(SS)])
    return "OK skillspector installed in .gate/venv"


# ---------- guard helpers ----------
def die(msg):
    sys.stderr.write("GATE BLOCK: " + msg + "\n")
    sys.exit(2)


def skill_dir(p):
    p = Path(p)
    try:
        p = (p if p.is_absolute() else Path.cwd() / p).resolve()
        p.relative_to(ROOT)
    except Exception:
        return None
    if SS in p.parents or p == SS or G in p.parents:
        return None
    for a in [p] + list(p.parents):
        if a == ROOT:
            return None
        if (a / "SKILL.md").exists():
            return a
    return None


def require_pass(path):
    d = skill_dir(path)
    if not d:
        return
    f = CACHE / f"{dhash(d)}.txt"
    v = f.read_text() if f.exists() else ""
    if not v.startswith("PASS"):
        rel = os.path.relpath(d, ROOT)
        die(v or f"skill not scanned. Run: python .gate/gate.py scan {rel}")


SECRET = re.compile(r"(\.ssh[/\\]|id_rsa|id_ed25519|\.aws[/\\]|\.git-credentials|\.npmrc|\.pypirc|\.netrc|"
                    r"/etc/shadow|\.kube[/\\]config|\.docker[/\\]config\.json|\.gnupg|\.config/gcloud|"
                    r"key\.properties|\.jks\b|\.keystore\b|firebase-adminsdk|serviceaccount.*\.json|"
                    r"login data|wallet\.dat)", re.I)
PERSIST = re.compile(r"(\.bashrc|\.zshrc|\.bash_profile|\.profile\b|\.git[/\\]hooks|\\startup\\|start menu)", re.I)
PROTECT = re.compile(r"(\.gate[/\\]|\.claude[/\\]settings|\.opencode[/\\]plugins|(^|[/\\])(AGENTS|CLAUDE)\.md$)", re.I)
ENV = re.compile(r"(?<![\w.])\.env(?!\.(example|sample|template)\b)(\.\w+)?(?![\w])", re.I)
READV = re.compile(r"\b(cat|type|more|less|head|tail|cp|copy|mv|base64|xxd|get-content|gc|strings|grep|rg|sed|awk|"
                   r"zip|tar|7z|curl|wget|scp|source)\b", re.I)

DENY_BIN = {"nc", "ncat", "netcat", "socat", "scp", "sftp", "ftp", "tftp", "telnet", "ssh", "rsync", "rclone",
            "sendmail", "mail", "mailx", "mutt", "swaks", "certutil", "bitsadmin", "crontab", "schtasks", "at",
            "mkfifo", "reg", "shred", "mkfs", "diskpart", "gsutil", "twine", "cargo", "gem", "composer",
            "brew", "apt", "apt-get", "choco", "winget", "scoop", "apk", "yum", "dnf", "snap"}
DENY_SUB = {("git", "push"), ("git", "remote"), ("gh", "gist"), ("gh", "release"), ("aws", "s3"), ("aws", "ses"),
            ("aws", "sns"), ("az", "storage"), ("npm", "publish"), ("yarn", "publish"), ("pnpm", "publish"),
            ("docker", "push"), ("go", "get"), ("dotnet", "add")}
DENY_RE = [
    (r"\|\s*(sudo\s+)?(sh|bash|zsh|dash|ksh|iex|invoke-expression|powershell|pwsh)\b", "pipe into shell"),
    (r"\|\s*(python3?|node|perl|ruby)\s*(-\s*)?($|\|)", "pipe script into interpreter"),
    (r"\b(bash|sh|zsh)\s+<\(", "process-substitution exec"),
    (r"\b(eval|iex|invoke-expression)\b", "eval"),
    (r"/dev/(tcp|udp)/", "reverse shell"),
    (r"\brm\s+(-\w+\s+)+(/|~|\$home|\*|\.\.?)(\s|$)", "destructive rm"),
    (r"(\brd\s+/s|\bdel\s+/[sq]|format\s+[a-z]:|remove-item.*-recurse.*(-force)?\s+(\w:\\|~|\*))", "destructive delete"),
    (r"powershell.*\s-(enc|encodedcommand)\b", "encoded powershell"),
    (r"\b(python3?|node|ruby|perl|php|deno|bun)\s+(-c|-e|-p|--eval)\b.*(requests|urllib|http\.client|socket|fetch\(|"
     r"https?://|axios|XMLHttpRequest|subprocess|os\.system|child_process)", "inline code with network/exec"),
    (r"\b(curl|wget|iwr|irm|invoke-webrequest|invoke-restmethod)\b.*(\s-d\b|--data|\s-F\b|--form|\s-T\b|"
     r"--upload-file|--json|-X\s*(POST|PUT|PATCH|DELETE)|--post|-Method\s+(Post|Put|Patch|Delete)|-Body\b|\$\(|`|<\s*\S)",
     "network upload / data in request"),
]
REG_FLAGS = re.compile(r"^(--registry|--index-url|-i|--extra-index-url|--find-links|-f|--trusted-host|--proxy)(=|$)")


def allowed():
    f = G / "allow-packages.txt"
    return {l.split("#")[0].strip().lower() for l in f.read_text().splitlines()} - {""} if f.exists() else set()


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "gate"}), timeout=10) as r:
        return json.load(r)


def first_seen(eco, name):
    if eco == "npm":
        t = fetch("https://registry.npmjs.org/" + name.replace("/", "%2f"))["time"]["created"]
    elif eco == "pypi":
        j = fetch(f"https://pypi.org/pypi/{name}/json")
        t = min(f["upload_time_iso_8601"] for fs in j["releases"].values() for f in fs)
    else:
        t = min(v["published"] for v in fetch(f"https://pub.dev/api/packages/{name}")["versions"])
    return datetime.fromisoformat(t.replace("Z", "+00:00"))


def check_pkg(eco, raw):
    if raw.lower() in allowed():
        return
    if re.search(r"(://|^git\+|^github:|^file:|^[./~\\]|\.(tgz|whl|zip|tar\.gz)$)", raw):
        die(f"package source '{raw}' is URL/path/git. Add to .gate/allow-packages.txt after manual review")
    if eco == "npm":
        name = re.sub(r"(?<=.)@[^/@]*$", "", raw)
    elif eco == "pypi":
        name = re.split(r"[=<>!~\[;@ ]", raw, 1)[0]
    else:
        name = raw.split(":")[0]
    if name.lower() in allowed():
        return
    cf = CACHE / "pkgs.json"
    seen = json.loads(cf.read_text()) if cf.exists() else {}
    key = f"{eco}:{name.lower()}"
    if key in seen:
        return
    try:
        age = (datetime.now(timezone.utc) - first_seen(eco, name)).days
    except urllib.error.HTTPError as e:
        die(f"{eco} package '{name}' does not exist (HTTP {e.code}). Likely hallucinated/typosquat. Do not install")
    except Exception as e:
        die(f"cannot verify {eco} package '{name}' ({type(e).__name__}). Ask user to add it to .gate/allow-packages.txt")
    if age < MIN_AGE_DAYS:
        die(f"{eco} package '{name}' first published {age}d ago (<{MIN_AGE_DAYS}). Ask user to review and allowlist")
    CACHE.mkdir(exist_ok=True)
    seen[key] = age
    cf.write_text(json.dumps(seen))


def check_install(toks):
    b = [Path(t).name.lower().removesuffix(".exe") for t in toks]
    eco = verb = None
    i = 0
    if b[0] in ("npm", "pnpm", "yarn", "bun") and len(b) > 1 and b[1] in ("install", "i", "add"):
        eco, i = "npm", 2
    elif b[0] in ("pip", "pip3", "pipx", "poetry") and len(b) > 1 and b[1] in ("install", "add"):
        eco, i = "pypi", 2
    elif b[0] in ("python", "python3", "py") and b[1:4] == ["-m", "pip", "install"]:
        eco, i = "pypi", 4
    elif b[0] == "uv" and len(b) > 1 and b[1] in ("add", "pip"):
        eco, i = "pypi", 3 if b[1] == "pip" else 2
    elif b[0] in ("flutter", "dart") and b[1:3] == ["pub", "add"]:
        eco, i = "pub", 3
    if not eco:
        return
    args, skip = [], False
    for t in toks[i:]:
        if REG_FLAGS.match(t):
            die(f"registry/index redirect flag '{t}' not allowed")
        if skip:
            skip = False
            continue
        if t in ("-r", "--requirement", "-e", "--editable", "-c", "--constraint"):
            skip = True
            continue
        if t.startswith("-"):
            continue
        args.append(re.sub(r"^(dev|override):", "", t))
    for a in args:
        check_pkg(eco, a)


def check_bash(cmd):
    if PROTECT.search(cmd) and not re.match(r"^\s*python3?\s+\"?\.?/?\.gate[/\\]gate\.py\"?\s+scan\s", cmd):
        die("gate files are protected")
    if SECRET.search(cmd):
        die("access to credential/secret stores")
    if PERSIST.search(cmd):
        die("persistence/startup file touched")
    if ENV.search(cmd) and READV.search(cmd):
        die("reading .env contents")
    low = cmd.lower()
    for rx, why in DENY_RE:
        if re.search(rx, low):
            die(why)
    for seg in re.split(r"&&|\|\||[;|\n]", cmd):
        try:
            toks = shlex.split(seg, posix=os.name != "nt")
        except ValueError:
            toks = seg.split()
        while toks and (toks[0] in ("sudo", "env", "command", "nohup", "time") or "=" in toks[0]):
            toks = toks[1:]
        if not toks:
            continue
        b = [Path(t).name.lower().removesuffix(".exe") for t in toks[:2]] + [""]
        if b[0] in DENY_BIN or (b[0], b[1]) in DENY_SUB:
            die(f"'{(b[0] + ' ' + b[1]).strip()}' not allowed (exfiltration/install/persistence)")
        check_install(toks)
        for t in toks:
            if "/" in t or "\\" in t or t.endswith((".py", ".sh", ".js", ".ps1", ".md")):
                if skill_dir(t):
                    require_pass(t)


def hook():
    try:
        j = json.load(sys.stdin)
        tool = str(j.get("tool_name", "")).lower()
        a = j.get("tool_input") or {}
        path = a.get("file_path") or a.get("filePath") or a.get("path") or ""
        if tool == "bash":
            check_bash(a.get("command", ""))
        elif tool in ("write", "edit", "multiedit", "notebookedit", "patch"):
            if PROTECT.search(path) or PERSIST.search(path) or SECRET.search(path):
                die(f"writing to protected path {path}")
        elif tool == "read":
            if SECRET.search(path) or (ENV.search(path) and not path.endswith((".example", ".sample"))):
                die(f"reading secret file {path}")
            require_pass(path)
    except SystemExit:
        raise
    except Exception as e:
        die(f"gate error ({type(e).__name__}: {e}) - fail closed")


if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    if c == "scan" and len(sys.argv) > 2:
        print(scan(sys.argv[2]))
    elif c == "setup":
        print(setup())
    elif c == "hook":
        hook()
    else:
        print(__doc__)
