# Science Bowl Packet Writer

This is a skill with instructions for an AI agent to write Science Bowl packets. It is intended for use with Google's Antigravity agent. However, with minimal tweaking, the skill can easily be imported to work with any other AI agent.

Unsure how to set up antigravity? Go to [https://antigravity.google/](https://antigravity.google/) and follow the instructions to import this as a skill.

## Style fidelity

Generated questions tend to drift toward long stems and long, unparallel answer choices — which
breaks the format, because competitors who buzz early have to repeat a multiple choice answer
verbatim. Two things guard against that:

- `references/STYLE.md` — the wording specification: word limits, banned constructions, and worked
  before/after rewrites. Every limit in it was measured from the packets in `references/past_packets/`.
- `scripts/check_style.py` — a mechanical linter for those rules, needing only the Python standard
  library.

```sh
python3 scripts/check_style.py packet.tex                        # flag violations
python3 scripts/check_style.py 'references/past_packets/*.tex' --summary     # see the real distribution
```

Thresholds are two-tier: the **target** for each limit is the median of the real packets, and the
**hard cap** (where the linter errors) is their p90. The real packets are themselves imperfect, so
running the linter over `references/past_packets/` reports a residue of genuine violations rather than zero.

Credits:

The reference files sent to the agent contain TeX versions of the MIT 2025 Science Bowl Packets. Find out more about MIT Science Bowl on their [website](https://www.mitsciencebowl.com/home). These are the property of MIT Science Bowl, and thus are not part of the same MIT License as the rest of the project.

If you like my stuff, consider supporting me on [Patreon](https://www.patreon.com/cw/origamikoala). Thanks!
