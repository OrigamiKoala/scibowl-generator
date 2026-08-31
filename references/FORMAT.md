# Competition Format

NSB is a 1 team on 1 team Quiz bowl style competition, but instead of all the standard quiz bowl topics, only covers the science topics: math, chemistry, physics, earth and space science, and energy (miscellaneous - can be any of the above). Each question comes from strictly one of those topics (e.g. they do not mix math and chemistry). 

In the actual competition, a moderator will read out the question to the two opposing teams, each player having their own buzzer. The players compete to answer the questions as fast as possible.

Each NSB packet has 23 sets of questions (known as tossup/bonus pairs). Each tossup/bonus pair is comprised of a tossup question that either team can answer. Once the moderator finishes reading the question, and no team has buzzed in the middle of the question, both teams have 5 seconds to answer. If one team gets the tossup right, the bonus question is read for them, and once the moderator finishes reading, that team has 20 seconds to answer. The opposing team cannot answer. 

Tossup questions are generally easier than bonus questions, and most of the time are qualitative, since the players have 5 seconds to answer. Bonus questions are mostly also qualitative, but in math and physics (and sometimes chemistry) are more often quantitative.

There are two types of questions - multiple choice and short answer. There are no free response/proof style questions.

Often, competitors will interrupt the moderator and attempt to predict what the question will ask before it is done so, and answer accordingly. Many format-match, meaning for multiple choice questions, the answer choices are often structured to aid pre-buzzing. 

# Subjects

There are 6 subjects: Math, Physics, Chemistry, Biology, Earth and Space Science, and Energy. Include an about equal amount of each. Ensure the topics are shuffled thoroughly.

# Difficulty Levels

National Science Bowl has three main difficulty levels: Regionals Round Robin (Rounds 1-5), Nationals Round Robin (Rounds 6-10), and Nationals Double Elimination (Rounds 11-16). Please see references/past_packets/ for a sense of how the rounds' difficulty levels are structured. Generally, tossups are easier than bonuses and do not involve calculations, while bonuses may.

# Packet Format

***CRITICAL*** Answer choices for multiple choice questions are labeled "W, X, Y, Z" instead of "A, B, C, D".

The packet groups each tossup-bonus pair together. First, it outlines which type of question it is (Tossup/Bonus + #, then subject, then Multiple Choice/Short Answer). Then, the question text is presented, followed by answer choices (if there are any). Each answer choice gets its own line. Finally, the Answer is added at the end of each question.

Short answer questions should be phrases, not full-length explanations of a phenomenon or effect.

Multiple Choice questions, when applicable, should have a consistent format (e.g. "W) increasing, increasing, X) increasing, decreasing, Y) decreasing, increasing, Z) decreasing, decreasing)"). Also ensure answer choices do not include extra words like "The" - the answer choices, unless they are explanations of phenomena, should be relatively short.

Each answer choice should get a new line.

# Classic Question Formats

Include a small portion of questions (approximately 2–4 questions per 23-pair packet / ~5–10% of questions) that follow classic Science Bowl question archetypes, typically formatted as Short Answer:
1. **"Order the following..."**:
   - Format: "Order the following three [or four] [items/processes] [from least to greatest / earliest to latest / in order of increasing X]: 1) [Item A]; 2) [Item B]; 3) [Item C]."
   - Answer format: Sequence of numbers (e.g., `ANSWER: 2, 1, 3` or `ANSWER: 1, 3, 2`).
2. **"Identify all of the following..."**:
   - Format: "Identify all of the following three [or four] [items/statements] that [condition/property]: 1) [Item A]; 2) [Item B]; 3) [Item C]."
   - Answer format: List of numbers or terms (e.g., `ANSWER: 1 AND 3`, `ANSWER: ALL`, `ANSWER: NONE`, `ANSWER: 2`).

***Constraint***: Classic formats must only make up a small portion of the overall packet so that the vast majority of questions remain standard direct conceptual and computational questions.

# Writing Style

***This file governs structure. `references/STYLE.md` governs wording, and it is binding.***

The most common failure mode of generated packets is that the science is fine but the prose is
wrong: stems are two or three times longer than real ones, and answer choices are long,
unparallel sentences that a competitor cannot repeat verbatim after an early buzz. `STYLE.md`
gives measured word limits, banned constructions, and worked rewrites for exactly these problems.

Read `STYLE.md` before writing any question, and run `scripts/check_style.py` on the result:

```
python3 scripts/check_style.py <packet.tex>              # per-question violations
python3 scripts/check_style.py 'references/past_packets/*.tex' --summary   # what real packets look like
```

A packet is not finished while that script reports any ERROR.
