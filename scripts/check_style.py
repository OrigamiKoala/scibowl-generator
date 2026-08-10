#!/usr/bin/env python3
"""Mechanical style checker for generated Science Bowl packets.

Checks the hard limits in references/STYLE.md. Every threshold here was measured
against the real packets in references/past_packets/ -- run this script on those files to see
what a passing packet looks like.

    python3 scripts/check_style.py packet.tex
    python3 scripts/check_style.py references/past_packets/*.tex --summary

Exit code is 1 if any ERROR-level violation is found, 0 otherwise. WARN-level
findings are style smells that need a human judgment call, not automatic rejection.
"""

import argparse
import glob
import re
import sys
from statistics import median

# Two tiers. TARGET is what STYLE.md asks writers to aim for (roughly the median of the
# real packets). CAP is where this script raises an ERROR -- set at the p90 of the real
# packets, so it fires only on genuine outliers rather than on ordinary questions.
# Keyed by (kind, "MC"/"SA"): multiple choice stems must be tighter than calculation
# stems, because they are the ones competitors buzz through.
# Measured over references/past_packets/ (n=798): multiple choice stems stay tight whether tossup or
# bonus (median 22-26, p90 43) because competitors buzz through them; short answer
# calculation stems legitimately need setup (bonus SA median 35, p90 68).
STEM_CAP = {          # p90 of the real packets
    ("TOSS-UP", "MC"): 40,
    ("TOSS-UP", "SA"): 45,
    ("BONUS", "MC"): 48,
    ("BONUS", "SA"): 65,
}
STEM_TARGET = {       # median of the real packets
    ("TOSS-UP", "MC"): 20,
    ("TOSS-UP", "SA"): 27,
    ("BONUS", "MC"): 26,
    ("BONUS", "SA"): 35,
}

CHOICE_WORD_TARGET = 3    # 65% of real choice sets have all four at or under this
CHOICE_WORD_WARN = 8      # p90 of real choices
CHOICE_WORD_CAP = 12      # beyond this a competitor cannot repeat it verbatim
CHOICE_SPREAD_CAP = 2     # 86% of real sets comply -- non-parallelism is the real defect
SHORT_ANSWER_CAP = 6

BANNED = [
    (r"\bconsider (?:a|an|the) (?:system|situation|scenario|case)\b", "throat-clearing opener"),
    (r"\bsuppose that\b", "throat-clearing opener"),
    (r"\bimagine (?:a|an|that)\b", "throat-clearing opener"),
    (r"\bin the context of\b", "throat-clearing opener"),
    (r"\blet us\b", "throat-clearing opener"),
    (r"\bassuming ideal\b", "hedging scaffold"),
    (r"\bneglecting all\b", "hedging scaffold"),
    (r"\bfor the purposes of this\b", "hedging scaffold"),
    (r"\bit is important to note\b", "meta-commentary"),
    (r"\bnote that\b", "meta-commentary"),
    (r"\bdo not assume\b", "hint to competitor"),
    (r"\bbe careful\b", "hint to competitor"),
    (r"\bkeep in mind\b", "hint to competitor"),
    (r"\brecall that\b", "hint to competitor"),
    (r"\bremember that\b", "hint to competitor"),
    (r"\bundergoes (?:a|an) \w+ation\b", "nominalization"),
    (r"\bexhibits an increase\b", "nominalization"),
    (r"\bis characterized by the presence of\b", "nominalization"),
    (r"\bthis question tests\b", "meta-commentary"),
]

STRUCTURAL_RE = re.compile(
    r"^\\(documentclass|usepackage|begin|end|section|subsection|subsubsection|title|author"
    r"|date|maketitle|newpage|geometry|includegraphics|item|label|caption|centering|hline"
    r"|vspace|hspace|clearpage|pagestyle|setlength|graphicspath|input|include)\b")
EMPH_RE = re.compile(r"\\(?:textbf|textit|emph|underline|texttt|textsc)\{([^{}]*)\}")
# "2) EARTH AND SPACE Multiple Choice ..." -> strip through the subject, keep the tag.
QHEADER_RE = re.compile(r"^\d+\)\s*[A-Z][A-Z &/\-]*\s+(?=(?:Multiple Choice|Short Answer)\b)")

CHOICE_RE = re.compile(r"^([WXYZ])\)\s*(.*)$")
ANSWER_RE = re.compile(r"^ANSWER:\s*(.*)$", re.IGNORECASE)
READ_RE = re.compile(r"\(read:[^)]*\)", re.IGNORECASE)
MATH_RE = re.compile(r"\$[^$]*\$")


def clean(text):
    """Strip LaTeX noise so word counts reflect what the moderator says."""
    text = text.replace("\\\\", " ").replace("\\newline", " ").replace("\\noindent", " ")
    text = READ_RE.sub(" ", text)
    text = MATH_RE.sub(" MATH ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    text = re.sub(r"[{}]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    return [w for w in clean(text).split() if re.search(r"[\w$]", w)]


def as_number(choice):
    t = clean(choice).replace(",", "").replace("%", "").replace("\\%", "").strip()
    t = re.sub(r"^(?:MATH)$", "", t)
    try:
        return float(t)
    except ValueError:
        return None


class Block:
    def __init__(self, kind, start_line):
        self.kind = kind          # "TOSS-UP" or "BONUS"
        self.start_line = start_line
        self.stem = []
        self.choices = []         # (letter, text, lineno)
        self.answer = None
        self.answer_line = None


def parse(path):
    """Tolerant parser -- the past packets use several slightly different layouts."""
    blocks = []
    kind = "TOSS-UP"
    cur = None
    with open(path, encoding="utf-8", errors="replace") as fh:
        lines = fh.read().split("\n")

    for i, raw in enumerate(lines, 1):
        s = raw.strip().replace("\\\\", "").replace("\\newline", "").strip()
        if not s:
            continue
        # Detect the tossup/bonus marker BEFORE skipping structural commands: some packets
        # carry it as \subsection*{TOSS-UP} rather than as body text.
        upper = s.upper()
        if "TOSS-UP" in upper or "TOSSUP" in upper:
            kind = "TOSS-UP"
            if len(upper) < 40:
                continue
        if re.search(r"\bBONUS\b", upper):
            kind = "BONUS"
            if len(upper) < 40:
                continue

        if STRUCTURAL_RE.match(s):
            continue
        # Packets differ in whether tags and ANSWER lines are wrapped in \textbf{...}.
        # Unwrap emphasis so those markers are visible to the classification below.
        s = EMPH_RE.sub(r"\1", s)
        s = s.replace("\\noindent", "").strip()
        if not s:
            continue
        # Some packets fuse the number, subject and type tag into one run-in header,
        # e.g. "2) EARTH AND SPACE Multiple Choice Which of the following...".
        s = QHEADER_RE.sub("", s)
        if not s:
            continue

        m = ANSWER_RE.match(s)
        if m:
            if cur is not None:
                cur.answer = m.group(1)
                cur.answer_line = i
                blocks.append(cur)
                cur = None
            continue

        m = CHOICE_RE.match(s)
        if m:
            # Some packets put the answer key in a separate section, so blocks are not
            # terminated by an ANSWER line. Start a new block whenever W) comes around
            # again or a set would overflow past four choices.
            if cur is not None and cur.choices and (m.group(1) == "W" or len(cur.choices) >= 4):
                blocks.append(cur)
                cur = None
            if cur is None:
                cur = Block(kind, i)
            cur.choices.append((m.group(1), m.group(2), i))
            continue

        if s.startswith("\\") or s.startswith("%"):
            continue
        if re.match(r"^\d+\)\s*[A-Z ]+$", s):     # "3) BIOLOGY" subject headers
            continue
        # A "Multiple Choice"/"Short Answer" tag always starts a question, and stem text
        # after a choice set means the previous block ended. Both matter for packets that
        # keep the answer key in a separate section instead of inline ANSWER lines.
        starts_question = bool(re.match(r"(multiple choice|short answer)\b", s, re.IGNORECASE))
        if cur is not None and (cur.choices or (starts_question and cur.stem)):
            blocks.append(cur)
            cur = None
        if cur is None:
            cur = Block(kind, i)
        cur.stem.append((s, i))

    if cur is not None and (cur.stem or cur.choices):
        blocks.append(cur)
    return blocks


def check(path):
    findings = []

    def err(line, msg):
        findings.append(("ERROR", path, line, msg))

    def warn(line, msg):
        findings.append(("WARN", path, line, msg))

    for b in parse(path):
        stem_text = " ".join(t for t, _ in b.stem)
        stem_line = b.stem[0][1] if b.stem else b.start_line
        body = re.sub(r"^\s*(multiple choice|short answer)\s*:?\s*", "", stem_text,
                      flags=re.IGNORECASE)

        # --- stem length -------------------------------------------------
        if body:
            n = len(words(body))
            style = "MC" if b.choices or re.match(r"\s*multiple choice", stem_text, re.I) else "SA"
            cap = STEM_CAP[(b.kind, style)]
            target = STEM_TARGET[(b.kind, style)]
            if n > cap:
                err(stem_line, f"{b.kind} {style} stem is {n} words (cap {cap}) -- "
                               f"cut setup or replace the question")
            elif n > target * 1.6:
                warn(stem_line, f"{b.kind} {style} stem is {n} words (target {target}) -- "
                                f"look for setup to cut")

        # --- banned constructions ---------------------------------------
        low = clean(body).lower()
        for pattern, label in BANNED:
            if re.search(pattern, low):
                m = re.search(pattern, low)
                err(stem_line, f"banned construction ({label}): \"{m.group(0)}\"")

        # --- interrogative placement -------------------------------------
        if body and "?" in body and not body.rstrip().endswith(("?", "?'", '?"')):
            tail = body[body.rindex("?") + 1:].strip()
            if len(tail.split()) > 3:
                warn(stem_line, "text continues after the question mark -- put the ask last")

        # --- choice set --------------------------------------------------
        if b.choices:
            if len(b.choices) != 4:
                err(b.choices[0][2], f"choice set has {len(b.choices)} choices, expected 4")
            letters = [c[0] for c in b.choices]
            if letters != ["W", "X", "Y", "Z"][:len(letters)]:
                err(b.choices[0][2], f"choices are labeled {''.join(letters)}, expected WXYZ")

            counts = []
            for letter, text, ln in b.choices:
                n = len(words(text))
                counts.append(n)
                if n > CHOICE_WORD_CAP:
                    err(ln, f"choice {letter}) is {n} words (cap {CHOICE_WORD_CAP}) -- "
                            f"competitors must repeat this verbatim")
                if re.match(r"^(the|a|an)\s", clean(text), re.IGNORECASE):
                    warn(ln, f"choice {letter}) starts with an article -- drop it")
                if clean(text).endswith("."):
                    err(ln, f"choice {letter}) ends with a period -- choices are phrases")

            if counts:
                spread = max(counts) - min(counts)
                # Non-parallelism is the real defect: four long-but-parallel explanation
                # choices are legitimate packet style, one long choice among short ones
                # is not.
                if spread > CHOICE_SPREAD_CAP:
                    err(b.choices[0][2],
                        f"choice lengths {counts} span {spread} words (cap {CHOICE_SPREAD_CAP}) "
                        f"-- make them parallel")
                elif max(counts) > CHOICE_WORD_WARN:
                    warn(b.choices[0][2],
                         f"choices run {counts} words (target {CHOICE_WORD_TARGET}) -- parallel, "
                         f"but can this be asked with shorter choices?")

            # numeric ordering
            nums = [as_number(t) for _, t, _ in b.choices]
            if all(v is not None for v in nums) and len(nums) == 4:
                if nums != sorted(nums) and nums != sorted(nums, reverse=True):
                    err(b.choices[0][2],
                        f"numeric choices {nums} are not monotonically ordered")

            # correct answer should not be the longest choice
            if b.answer:
                m = re.match(r"^([WXYZ])\)", b.answer.strip(), re.IGNORECASE)
                if m:
                    correct = m.group(1).upper()
                    idx = next((i for i, c in enumerate(b.choices) if c[0] == correct), None)
                    if idx is not None and len(counts) == 4:
                        if counts[idx] == max(counts) and counts.count(max(counts)) == 1 \
                                and max(counts) - min(counts) >= 2:
                            warn(b.answer_line,
                                 f"correct choice {correct}) is the uniquely longest "
                                 f"({counts[idx]} words vs {counts}) -- a known giveaway")

        # --- short answer length -----------------------------------------
        elif b.answer:
            ans = re.sub(r"\((?:accept|do not accept)[^)]*\)", "", b.answer,
                         flags=re.IGNORECASE)
            n = len(words(ans))
            if n > SHORT_ANSWER_CAP:
                err(b.answer_line,
                    f"short answer is {n} words (cap {SHORT_ANSWER_CAP}) -- "
                    f"ask for the name of the thing, not an explanation")

    return findings


def stats(path):
    stems, choices, spreads = [], [], []
    for b in parse(path):
        body = re.sub(r"^\s*(multiple choice|short answer)\s*:?\s*", "",
                      " ".join(t for t, _ in b.stem), flags=re.IGNORECASE)
        if body:
            stems.append(len(words(body)))
        cs = [len(words(t)) for _, t, _ in b.choices]
        choices.extend(cs)
        if len(cs) == 4:
            spreads.append(max(cs) - min(cs))
    return stems, choices, spreads


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--summary", action="store_true",
                    help="print corpus statistics instead of per-question violations")
    args = ap.parse_args()

    paths = []
    for f in args.files:
        paths.extend(sorted(glob.glob(f)) or [f])

    if args.summary:
        alls, allc, allsp = [], [], []
        for p in paths:
            s, c, sp = stats(p)
            alls.extend(s)
            allc.extend(c)
            allsp.extend(sp)
        if alls:
            print(f"stems   n={len(alls):4d}  median={median(alls):5.1f}  "
                  f"p90={sorted(alls)[int(.9 * len(alls))]}  max={max(alls)}")
        if allc:
            print(f"choices n={len(allc):4d}  median={median(allc):5.1f}  "
                  f"p90={sorted(allc)[int(.9 * len(allc))]}  max={max(allc)}")
        if allsp:
            ok = sum(1 for x in allsp if x <= CHOICE_SPREAD_CAP)
            print(f"sets    n={len(allsp):4d}  median spread={median(allsp):5.1f}  "
                  f"within cap={ok}/{len(allsp)} ({100 * ok // len(allsp)}%)")
        return 0

    findings = []
    for p in paths:
        findings.extend(check(p))

    errors = [f for f in findings if f[0] == "ERROR"]
    for level, path, line, msg in findings:
        print(f"{path}:{line}: {level}: {msg}")

    print(f"\n{len(errors)} error(s), {len(findings) - len(errors)} warning(s) "
          f"across {len(paths)} file(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
