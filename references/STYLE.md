# Writing Style Guide

***This file is the authority on HOW questions are worded. `FORMAT.md` governs structure; this file governs prose.***

Every rule below was measured against the 16 real packets in `references/past_packets/`. The numbers are not
aspirational — they describe what real Science Bowl questions actually look like. A question that
violates them does not read like Science Bowl, no matter how good the science is.

---

## 1. The buzz mechanic (why brevity is not cosmetic)

The moderator reads the stem, then reads W, X, Y, Z aloud in order. Strong competitors **interrupt**
— they buzz partway through the choices, or even during the stem, as soon as they can predict the
answer. When they buzz on a multiple choice question they must produce the choice **exactly**: the
letter, or the choice text verbatim. There is no partial credit and no paraphrase.

Two consequences that drive every rule in this document:

1. **A choice a competitor cannot repeat from memory is a broken choice.** If a player has to
   re-listen to "Dissolved carbon dioxide reacts with water to form carbonate, which further yields
   carbonic acid" to answer it, the question has stopped testing science and started testing
   short-term memory. Choices are 1-3 words because players must be able to *say them back*.
2. **A choice set must be predictable before it is read.** When the stem is "Which of the following
   has the highest electronegativity?", a competitor should be able to guess that the choices are
   four element symbols and buzz on W. Parallel, minimal, guessable choice sets are what make
   early buzzing possible. Ornamental variety destroys it.

Long stems hurt for the same reason in reverse: every word before the interrogative is a word the
competitor must hold in memory before they know what is being asked.

---

## 2. Hard limits

These are enforced by `scripts/check_style.py`. Treat them as pass/fail, not as guidelines.

Every number below is measured from the 16 real packets in `references/past_packets/` (n=798 questions):
the **target** column is the real median, the **hard cap** column is the real p90. Writing to the
target puts a question in the middle of the real distribution; exceeding the cap puts it outside
90% of everything the competition has actually asked.

| Element | Target | Hard cap |
|---|---|---|
| Tossup stem, multiple choice | 20 words | 40 words |
| Tossup stem, short answer | 27 words | 45 words |
| Bonus stem, multiple choice | 26 words | 48 words |
| Bonus stem, short answer | 35 words | 65 words |
| Each answer choice | 1-3 words | 12 words |
| Word-count spread across a choice set (longest − shortest) | 0 | 2 |
| Short answer answer | 1-3 words | 6 words |

Word counts exclude the `Multiple Choice` / `Short Answer` tag and any `(read: ...)` guides.

Note the asymmetry: **multiple choice stems stay tight whether tossup or bonus** (median 20-26),
because those are the questions competitors buzz through. Short answer calculation bonuses are the
only place where real packets run long, because a multi-step physics problem genuinely needs its
setup. Verbosity is never justified by "it's a bonus" — only by "it's a calculation".

Other measured facts worth internalizing: choices median **2** words; **65%** of choice sets have
all four choices at ≤3 words; **86%** have a word-count spread of ≤2; **52%** have all four choices
at *identical* word counts; **100%** of purely numeric sets (27/27) are monotonically ordered.

If a concept genuinely cannot be tested inside these limits, it is the wrong concept for this
format. Replace the question — do not stretch the limits.

---

## 3. Answer choice rules

**Choices are noun phrases, not sentences.** No articles, no verbs where a noun will do, no
terminal punctuation. Capitalize the first letter only.

```
GOOD                          BAD
W) Adiabatic                  W) The process is adiabatic.
X) Isothermal                 X) An isothermal process
Y) Isobaric                   Y) The process occurs at constant pressure
Z) Isochoric                  Z) Constant-volume (isochoric) process
```

**Strict parallelism.** All four choices share one grammatical shape, one level of specificity, and
close to one length. If W is a bare element symbol, X, Y and Z are bare element symbols.

```
GOOD              BAD
W) H              W) Hydrogen
X) C              X) C
Y) N              Y) Nitrogen
Z) O              Z) O
```

**Numeric choices are always monotonically ordered**, ascending or descending. This is 27/27 in the
real packets — there are no exceptions. Order by value, never by correctness.

```
W) 100      W) 0.1
X) 10       X) 1
Y) 1        Y) 10
Z) 0.1      Z) 100
```

**Never make the correct answer the longest or most-qualified choice.** The single most common tell
in machine-written questions is a correct answer padded with a qualifier the distractors lack
("...at constant pressure", "...under ideal conditions"). Competitors learn to pick the long one.
If the correct choice needs a qualifier to be correct, move the qualifier into the stem.

**Compound choices use the factorial grid.** When a question asks about two variables at once, the
four choices are the 2x2 product, in a fixed order, with no other variation:

```
W) Increase, increase          W) Attractive, proportional to $1/r^{2}$
X) Increase, decrease          X) Attractive, proportional to $1/r^{4}$
Y) Decrease, increase          Y) Repulsive, proportional to $1/r^{2}$
Z) Decrease, decrease          Z) Repulsive, proportional to $1/r^{4}$
```

This is the highest-value pattern in the format: it lets a competitor who knows one of the two
variables halve the field and buzz. Prefer it whenever a question has two axes.

**Distractors are wrong, not vague.** Each distractor is the exact answer a student reaches by
making one specific, identifiable mistake. A distractor nobody would choose wastes a slot.

---

## 4. Stem rules

**Open with the question frame, not with scenery.** `Which of the following` is the single most
common stem opening in the real packets (68 of 191 multiple choice questions). It is not a cliché to
avoid — it is the house style, and it tells the competitor what shape the answer will take before
the choices are read.

**One sentence of setup, maximum two.** Real packets use a named person and a concrete action:

> Josh places a 10-gram wooden block at rest on his desk, then applies a constant force of 10
> millinewtons to the block along the desk's surface.

Named characters (Josh, Yunyi, Mingwen, Juliet, Elle, Stella, Penelope) are used constantly. Use
them. They are shorter than "a student" constructions and they read naturally aloud.

**Put the interrogative last.** Setup, then the question, then choices. Never bury the ask mid-stem.

**Banned constructions.** These are the specific tics that make generated questions read wrong.
None of them appear in the real packets:

- Throat-clearing openers: *Consider a system in which…*, *Suppose that…*, *Imagine a scenario
  where…*, *In the context of…*, *Let us examine…*
- Hedging and scaffolding: *Assuming ideal behavior…*, *Neglecting all other effects…*, *For the
  purposes of this question…*, *It is important to note that…*
- Nominalizations where a verb works: *undergoes a transformation* → *transforms*; *exhibits an
  increase in* → *increases*; *is characterized by the presence of* → *has*
- Instructions and hints: *Do not assume…*, *Be careful to account for…*, *Recall that…*,
  *Remember that…*. Never tell the competitor what the trap is.
- Meta-commentary of any kind. No difficulty notes, no "this tests…", no parentheticals explaining
  the point of the question.
- Redundant precision: *a temperature of exactly 25 degrees Celsius* → *25 degrees Celsius*

**Write for the ear.** Every question is read aloud once. Read the stem out loud before accepting
it. If you run out of breath, stumble, or have to re-read a clause, cut it. Prefer short
coordinate clauses over nested subordinate ones.

**Pronunciation guides.** Uncommon proper nouns, technical terms, and *all* non-trivial math get an
inline `(read: ...)` guide, exactly as in the real packets:

```
hexosaminidase (read: hex-oh-sah-MIN-ee-days)
Bremsstrahlung (read: bremz-struh-luhng)
$16^{16}$ (read: the quantity 16 to the power of 16)
$R/2$ (read: R over two)
```

Stress the emphasized syllable in CAPS. Math is spelled out the way a moderator would say it.

---

## 5. Short answer rules

The answer is a **phrase**: a term, a number, a name. Never a sentence, never an explanation.

```
GOOD                              BAD
ANSWER: FRAMESHIFT MUTATION       ANSWER: IT IS A FRAMESHIFT MUTATION BECAUSE THE
ANSWER: 63                          INSERTION OF FOUR BASE PAIRS SHIFTS THE READING FRAME
ANSWER: PLURIPOTENT
```

Answers are written in ALL CAPS. Where a competitor could reasonably say a synonym, an abbreviation,
or a longer form, add an accept list — and where a near-miss must be rejected, say so explicitly:

```
ANSWER: PRINCIPLE OF MAXIMUM PARSIMONY (ACCEPT: MAXIMUM PARSIMONY, PARSIMONY, OCCAM'S RAZOR)
ANSWER: MAJOR HISTOCOMPATIBILITY COMPLEX (ACCEPT: MHC I, DO NOT ACCEPT: MHC II)
ANSWER: 5 SIGMA, 1 PI (ACCEPT: 5 AND 1, DO NOT ACCEPT: 1 AND 5)
```

If a short answer question can only be answered with a full sentence, it is a bad question for this
format. Rewrite it to ask for the name of the thing.

### Classic list formats ("Order the following" / "Identify all of the following")

A small portion of short answer questions (~2–4 questions per 23-pair packet / ~5–10%) should follow classic Science Bowl list structures:

1. **Ordering Questions**:
   - Stem pattern: `Order the following three [items] [by increasing X / from least to greatest / from earliest to latest / from first to last]: 1) Item A; 2) Item B; 3) Item C.`
   - Answer format: `ANSWER: 2, 1, 3` (or the correct numerical sequence).
2. **Identification Questions**:
   - Stem pattern: `Identify all of the following three [items/statements] that [property/condition]: 1) Item A; 2) Item B; 3) Item C.`
   - Answer format: `ANSWER: 1 AND 3` (with synonyms where helpful: `(ACCEPT: 3 AND 1)`, or `ANSWER: ALL`, `ANSWER: NONE`, `ANSWER: 2`).

**Rules for classic formats**:
- Number items clearly with `1)`, `2)`, `3)` separated by semicolons.
- Keep listed items succinct so the stem stays strictly under the short answer word cap (45 words for tossup, 65 words for bonus).
- Do not overuse them: classic formats must remain a small portion of the packet to maintain pace and variety.

---

## 6. Worked rewrites

Each "before" below is the kind of output this skill has actually produced. Each "after" is what the
same idea looks like in packet style.

**Verbose stem, unparallel choices**

> BEFORE
> Multiple Choice: Consider an aqueous solution in which a researcher named Dr. Chen is carefully
> investigating the manner in which the solubility of calcium carbonate changes as the temperature
> of the solution is gradually increased. Assuming ideal behavior, which of the following statements
> would best explain the observation that the solubility is seen to decrease?
> W) The process of dissolving calcium carbonate is an exothermic process
> X) Dissolution is endothermic
> Y) The entropy of the solution increases when calcium carbonate dissolves
> Z) Entropy decreases

> AFTER
> Multiple Choice Yunyi observes that the solubility of calcium carbonate decreases as temperature
> increases. Which of the following best explains this?
> W) Dissolution is endothermic
> X) Dissolution is exothermic
> Y) Dissolution increases entropy
> Z) Dissolution decreases entropy

*61 words to 21; choices from 5.5 words average to 3, all parallel, spread of 0.*

**Correct answer padded and obvious**

> BEFORE
> W) Covalent bonding
> X) Ionic bonding
> Y) Van der Waals forces, which are weak intermolecular attractions
> Z) Dipole-dipole

> AFTER
> W) Covalent
> X) Ionic
> Y) Van der Waals
> Z) Dipole-dipole

**Numeric choices out of order**

> BEFORE
> W) 1        AFTER
> X) 1000     W) 1
> Y) 10       X) 10
> Z) 100      Y) 100
>             Z) 1000

**Short answer written as an explanation**

> BEFORE
> Short Answer: Explain what type of mutation results when four base pairs are inserted into a gene
> and describe its effect on the resulting protein.
> ANSWER: A FRAMESHIFT MUTATION, WHICH SHIFTS THE READING FRAME AND TYPICALLY PRODUCES A
> NONFUNCTIONAL TRUNCATED PROTEIN

> AFTER
> Short Answer Tay-Sachs disease is caused by a 4 base pair insertion into the hexosaminidase
> (read: hex-oh-sah-MIN-ee-days) A gene. This insertion is an example of what type of mutation?
> ANSWER: FRAMESHIFT MUTATION

---

## 7. Self-check before submitting any question

Run every question through this list. Any "no" means rewrite, not justify.

1. Is the stem under its cap (see the table in §2) with the interrogative at the end?
2. Are all four choices ≤3 words, or is there a specific reason they cannot be?
3. Is the longest choice within 2 words of the shortest?
4. Do all four choices have the same grammatical shape?
5. Are numeric choices monotonically ordered?
6. Is the correct answer *not* the longest choice?
7. Could a competitor who knows the science buzz before the last choice is read?
8. Does the stem contain zero banned constructions, hints, or commentary?
9. Read it aloud — does it sound like the moderator is reading a real packet?
