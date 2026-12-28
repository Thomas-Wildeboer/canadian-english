#!/usr/bin/env python3
"""Flag likely British-only and American-only spellings in Canadian prose.

Usage: check_canadian.py FILE [FILE ...] [--include-quotes]    ("-" reads stdin)

Reads plain text, Markdown, LaTeX or HTML. Skips code, URLs, markup and double-quoted
text. Reports only and never edits. Exit codes: 0 clean, 1 hits, 2 unreadable file.
"""
import argparse
import re
import sys

ISE_OK = set("""advertise advise anise appraise apprise arise braise bruise chastise chemise
circumcise comprise compromise concise cruise demise despise devise disguise enterprise
excise exercise expertise franchise guise improvise incise liaise malaise marquise mayonnaise
merchandise noise paradise poise porpoise practise praise precise premise promise raise reprise
revise rise supervise surmise surprise televise tortoise treatise turquoise valise vise
wise""".split())
OUR = ("arbor ardor armor behavior candor clamor color endeavor favor fervor flavor harbor honor "
       "humor labor neighbor odor parlor rancor rigor rumor savor splendor tumor valor vapor vigor").split()
LL = ("cancel channel counsel dial equal fuel funnel jewel label level marvel model panel quarrel "
      "shovel signal total towel travel tunnel").split()

RULES = [(re.compile(p, f), fix) for p, f, fix in [
    # American only
    (r"\b(?:un|dis|mis|multi)?(?:%s)(?:s|ed|ing|ful|fully|less|able|ably|al|ally|ist|ite|ites|er|ers|"
     r"hood|hoods|ly|y)?\b" % "|".join(OUR), re.I, "-our spelling"),
    (r"\b(?:epi)?center(?:s|ed|ing|piece)?\b", re.I, "centre"),
    (r"\b(?:fiber|theater|liter|caliber|somber|specter|luster|(?:kilo|centi|milli|nano|micro)meter"
     r"|(?:milli)liter)s?\b", re.I, "-re spelling"),
    (r"\b(?:defense|offense)s?\b", re.I, "defence, offence"),
    (r"\bpractic(?:ed|ing)\b", re.I, "practised, practising"),
    (r"\b(?:re|mis|un)?(?:%s)(?:ed|ing|er|ers|or|ors)\b" % "|".join(LL), re.I, "double the l"),
    (r"\bmarvelous(?:ly)?\b", re.I, "marvellous"),
    (r"\benroll(?:s|ment|ments)?\b", re.I, "enrol, enrolment"),
    (r"\bgray(?:s|er|ish|scale)?\b", 0, "grey"),
    (r"\bcatalog(?:s|ed|ing)?\b", re.I, "catalogue"),
    (r"\bjewelry\b", re.I, "jewellery"),
    (r"\bmaneuver\w*", re.I, "manoeuvre"),
    # British only
    (r"\b(?:cata|para|hydro|dia|electro|ana)lys(?:e|ed|ing|er|ers)\b", re.I, "-yze spelling"),
    (r"\bwhilst\b", re.I, "while"),
    (r"\bamongst\b", re.I, "among"),
    (r"\b(?:learnt|spelt|dreamt|burnt)\b", re.I, "-ed form, if a past tense"),
    (r"\bmaths\b", re.I, "math"),
    (r"\bprogrammes?\b", re.I, "program"),
    (r"\btyres?\b", re.I, "tire"),
    (r"\bkerbs?\b", re.I, "curb"),
    (r"\baluminium\b", re.I, "aluminum"),
    (r"\bartefact\w*", re.I, "artifact"),
    (r"\bsceptic\w*", re.I, "skeptic"),
    (r"\bfulfils?\b", re.I, "fulfill"),
    (r"\b(?:an)?aesthe(?:sia|tist|tise|tize)\w*|\banaesthetic\w*|\b(?:ortho)?paedi\w+|\bgynaeco\w+"
     r"|\bhaem[ao]\w+|\boestro\w+|\bfoet(?:us|al)\w*|\bleukaemi\w+|\banaemi\w+|\bpalaeo\w+"
     r"|\bdiarrhoea\w*|\bencyclopaedi\w+|\boesophag\w+", re.I, "simple e"),
]]
ISE = re.compile(r"\b([a-z]+?)is(e|es|ed|ing|er|ers|ation|ations|ational)\b", re.I)

FULL = [r"```.*?```", r"~~~.*?~~~", r"<!--.*?-->", r"<(script|style|code|pre)\b.*?</\1>",
        r"\\begin\{(verbatim|lstlisting|minted)\}.*?\\end\{\1\}", r"`[^`\n]+`",
        r"</?[a-zA-Z][^>]*>", r"(?:https?://|www\.)\S+", r"\S+@\S+\.\w+",
        r"\\(?:begin|end|label|ref|eqref|autoref|cref|Cref|\w*cite\w*|input|include|includegraphics|"
        r"usepackage|bibliography|bibliographystyle|color|definecolor|textcolor|url)\*?(?:\[[^\]]*\])*\{[^}]*\}",
        r"\\[a-zA-Z]+\*?"]
QUOTES = [r'"[^"\n]*"', r"\u201c[^\u201d\n]*\u201d", r"``[^\n]*?''"]


def mask(text, include_quotes):
    """Blank out skipped spans, keeping line and column positions."""
    for pat in FULL + ([] if include_quotes else QUOTES):
        text = re.sub(pat, lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=re.S)
    return text


def is_ise_word(m):
    """True when an -ise word should take -ize, rather than being spelled with s everywhere."""
    base = m.group(1).lower() + "ise"
    return len(base) > 5 and base not in ISE_OK and not base.endswith("wise")


def check(text, include_quotes=False):
    clean = mask(text, include_quotes)
    hits = [(m.start(), m.group(), fix) for rx, fix in RULES for m in rx.finditer(clean)]
    hits += [(m.start(), m.group(), "-ize spelling") for m in ISE.finditer(clean) if is_ise_word(m)]
    out = []
    for pos, word, fix in sorted(set(hits)):
        line = clean.count("\n", 0, pos) + 1
        out.append((line, pos - clean.rfind("\n", 0, pos), word, fix))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--include-quotes", action="store_true", help="also check double-quoted text")
    args = ap.parse_args()
    total = 0
    for name in args.files:
        try:
            text = sys.stdin.read() if name == "-" else open(name, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as err:
            print(f"{name}: cannot read ({err})", file=sys.stderr)
            return 2
        for line, col, word, fix in check(text, args.include_quotes):
            print(f"{name}:{line}:{col}: {word} -> {fix}")
            total += 1
    print(f"{total} possible issue(s). Names, titles and technical terms may be correct as written.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
