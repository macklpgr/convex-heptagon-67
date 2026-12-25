"""Write the three formulas, check their hashes, refute them with CaDiCaL and replay the certificates.

usage: python3 replay.py              the three formulas (unsatisfiable)
       python3 replay.py --controls   also (8,1), (6,3) and 12, which are satisfiable
"""
import hashlib, json, pathlib, subprocess, sys, tempfile

here = pathlib.Path(__file__).resolve().parent
ROWS = [
    ("two", ["9", "1"], "8fde8687d953b2fea30ddf3e5f32ea1ada3266de05a63fbba11c944193922db2"),
    ("two", ["7", "3"], "43244f34d2205e462beaebc83d98750d9ff03be54795b6739e6d364db3833b3a"),
    ("weak", ["14"], "38b77127b0010ec3f438ebde6ab1257aa0713cd7817fc9a07b0b50a3fbec4ce3"),
]
CONTROLS = [("two", ["8", "1"]), ("two", ["6", "3"]), ("weak", ["12"])]


def solve(cnf, lrat):
    return subprocess.run(["cadical", "--seed=0", "-q", "--lrat", "--no-binary", cnf, lrat],
                          stdout=subprocess.DEVNULL).returncode


good = True
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    for g in ("two", "weak"):
        subprocess.run(["c++", "-std=c++17", "-O2", here / f"{g}.cpp", "-o", d / g], check=True)
    cnf, lrat = d / "f.cnf", d / "f.lrat"
    for g, args, want in ROWS:
        subprocess.run([d / g, *args, cnf], check=True, stderr=subprocess.DEVNULL)
        same = hashlib.sha256(cnf.read_bytes()).hexdigest() == want
        r = {}
        if solve(cnf, lrat) == 20:
            out = subprocess.run([sys.executable, "-I", here / "es7.py", "replay", cnf, lrat],
                                 capture_output=True, text=True)
            r = json.loads(out.stdout) if out.returncode == 0 else {}
        ok = same and r.get("unsat_verified") is True and r.get("cnf_sha256") == want
        good &= ok
        print(f"{g} {' '.join(args)}: {'unsatisfiable, certificate accepted, %d steps' % r['derived_clauses'] if ok else 'FAILED'}", flush=True)
    if "--controls" in sys.argv:
        for g, args in CONTROLS:
            subprocess.run([d / g, *args, cnf], check=True, stderr=subprocess.DEVNULL)
            ok = solve(cnf, lrat) == 10
            good &= ok
            print(f"{g} {' '.join(args)}: {'satisfiable, as expected' if ok else 'FAILED'}", flush=True)
sys.exit(not good)
