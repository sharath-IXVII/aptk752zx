# every letter in the captions must exist in the font that draws it
import sys,glob,re
from fontTools.ttLib import TTFont
F={l:set(TTFont(f"fonts/{l}-700.ttf").getBestCmap()) for l in("hi","te","kn")}; P=set(TTFont("fonts/poppins-700.ttf").getBestCmap())
import importlib; sys.path.insert(0,".")
for f in sorted(glob.glob("words_*.py")):
    m=importlib.import_module(f[:-3]); W=next(v for v in vars(m).values() if isinstance(v,dict) and "hi" in v and isinstance(v["hi"],dict))
    for l in F:
        for key,t in W[l].items():
            t=re.sub(r"\[\w+\]\s*","",t); t=re.sub(r"\|\w+","",t).replace("*","")
            bad={c for c in t if c!=" " and ord(c) not in (P if c in ".,?!:;-" else F[l]) and c not in "\u200c\u200d"}
            if bad: print(f,l,key,bad)
print("done")
