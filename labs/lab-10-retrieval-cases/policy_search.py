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


def retrieve(query, docs, k):
    # TODO: score by shared words, skip retired documents, sort, cut to k
    return []


def check_answer(answer, docs, retrieved):
    # TODO: NO_CITATION, UNKNOWN_DOC, RETIRED_DOC and NOT_RETRIEVED codes
    return []
