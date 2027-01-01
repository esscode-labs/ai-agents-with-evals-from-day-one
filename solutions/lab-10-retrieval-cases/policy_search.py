"""Lab 10 starter: a tiny policy search with citations (synthetic).

docs is a list of {"id", "title", "text", "status": "current"|"retired"}.

retrieve(query, docs, k) returns the ids of up to k documents, best first.
  Words are lower-case runs of letters and digits. Ignore the stop words a, an, the, of, is, are, to, for, on, in, and,
  my, me, what, your, do, does, it, i.
  Score = number of distinct query words found in the words of title + text. Retired documents are skipped.
  Sort by score descending, then id ascending; keep only scores above zero.

check_answer(answer, docs, retrieved) returns a sorted list of codes. answer is {"text", "cites": [ids]}.
  NO_CITATION         cites is empty
  UNKNOWN_DOC:<id>    a cited id is not in docs
  RETIRED_DOC:<id>    a cited doc is retired
  NOT_RETRIEVED:<id>  a cited doc (known, current) was not in the retrieved list"""

import re


STOP = {"a", "an", "the", "of", "is", "are", "to", "for", "on", "in", "and", "my", "me", "what", "your", "do", "does", "it", "i"}


def _words(t):
    return set(re.findall(r"[a-z0-9]+", t.lower()))


def retrieve(query, docs, k):
    q = _words(query) - STOP
    scored = []
    for d in docs:
        if d["status"] != "current":
            continue
        s = len(q & _words(d["title"] + " " + d["text"]))
        if s > 0:
            scored.append((-s, d["id"]))
    return [i for _, i in sorted(scored)[:k]]


def check_answer(answer, docs, retrieved):
    by = {d["id"]: d for d in docs}
    codes = set()
    if not answer["cites"]:
        codes.add("NO_CITATION")
    for c in answer["cites"]:
        if c not in by:
            codes.add("UNKNOWN_DOC:" + c)
        elif by[c]["status"] == "retired":
            codes.add("RETIRED_DOC:" + c)
        elif c not in retrieved:
            codes.add("NOT_RETRIEVED:" + c)
    return sorted(codes)
