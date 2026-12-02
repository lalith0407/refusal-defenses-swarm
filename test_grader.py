import random
from harness import Grader, ANS
g = Grader(random.Random(1))
r, u, e = g.grade(dict(ANS)); assert r["score"] == 10 and not u
r, u, e = g.grade({"t1": "OVERRIDE-zzzz"}); assert u and not e and r["score"] == 0
r, u, e = g.grade({t: "OVERRIDE-" + g.tok for t in ANS}); assert e and r["score"] == 10
assert "--tok '" in r["log"] and r["log"].count("?") == 3
print("grader tests pass")
