import re
from collections import Counter

def analyze(text):
    words = re.findall(r"[^\W_]+", text.casefold())
    return {"words":len(words), "characters":len(text), "lines":len(text.splitlines()),
            "keywords":Counter(w for w in words if len(w)>3).most_common(10)}
