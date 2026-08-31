---
name: scibowl-generator
description: Handles the end-to-end generation of a science bowl packet.
compatibility: Requires python3 with numpy and scipy
allowed-tools: code_execution web_search
metadata:
  agents: ./AGENTS.md
---

# Skill: End-to-End Science Bowl Generation Engine

## Objective
Coordinate a structured, multi-agent assembly line to generate complex National Science Bowl questions that test deep conceptual understanding while guaranteeing LaTeX compilability and absolute mathematical precision.

## Shared File Environment Matrix
All agents operate within the same environment.
- **Reference Assets**: `references/FORMAT.md`, `references/STYLE.md`, `references/EXCLUDED_TOPICS.md`
- **Historical Data**: `references/past_packets/`
- **Tooling**: `scripts/check_style.py` — mechanical style linter, calibrated against `references/past_packets/`
- **Pipeline Artifacts**: `Master Outline` (Text) $\rightarrow$ `Problems` (LaTeX) $\rightarrow$ `Problems` (style-edited) $\rightarrow$ Final Compiled Output

---

## Execution Steps & Pipeline Protocol

### Execution Constraints
- DO NOT simulate multiple roles inside a single LLM context window.
- You MUST explicitly spawn subagents using the `spawn` or `sub_agents` command/tool to provision separated, isolated subagents.
- Await the asynchronous callback or Artifact generation from the subagent before proceeding.

### Step 1: Blueprint Configuration (Director & Brainstorm)
- **Director** validates that all reference files are present in the workspace, including `references/STYLE.md` and `scripts/check_style.py`.
- **Brainstorm** reads the format parameters and past test sets. It outputs the `Master Outline` mapping a science bowl question idea for each designated question slot. It incorporates a small portion of classic Science Bowl question formats (e.g. "order the following", "identify all of the following", ~2–4 questions per packet).
- For every multiple choice idea, the `Master Outline` must include a sketch of the four intended answer choices. An idea whose choices cannot be written as four short parallel phrases is discarded at this stage, before any drafting effort is spent on it.

### Step 2: Drafting & Graphic Rendering (Writer)
- **Writer** parses each sketch from the `Master Outline`.
- **Formatting Directives**:
  - Use `\ch{}` from the `chemformula` package for all reactions. Never use `mhchem`.
  - Every graph, phase diagram, or cell schematic must be coded natively using LaTeX `TikZ` syntax.
  - No bold characters (`\textbf` or `\mathbf`) are allowed inside math environments or regular text blocks.
  - The writing style must follow `references/STYLE.md`, which carries measured word limits, banned constructions, and worked rewrites. Multiple choice stems target 20-26 words; answer choices are 1-3 word parallel noun phrases.
  - Draft the four answer choices before finalizing the stem. A concept that cannot be tested with four short parallel choices is the wrong concept — send it back to Brainstorm rather than padding the choices.

### Step 2.5: Style Editing Pass (Stylist)
- **Stylist** takes the `Problems` document and rewrites the prose of every question to match `references/STYLE.md`, without touching the science.
- It runs `python3 scripts/check_style.py <problems file>` and fixes every reported ERROR, then re-reads each question for the defects the script cannot see: weird phrasing, buried interrogatives, unnatural register.
- **Why this is its own step**: style is the most common failure mode of generated packets, and a reviewer checking correctness *and* scope *and* style will silently deprioritize style. One agent owns it and nothing else.
- If a question cannot comply without changing what it tests, the Stylist flags it and the **Director** routes it back to Brainstorm/Writer for replacement.
- The Stylist may not add hints, hedges, or commentary; removing them is part of the job.

### Step 3: Blind Verification & Distractor Assertion (Solver)
- **Solver** reads *only* the problem text block. It must programmatically evaluate the problem inside the sandbox to isolate the unique true value before looking at the choices.
- **Mathematical Integrity**: It must verify that numbers are mathematically consistent (e.g., cell potentials match Gibbs free energy changes, equilibrium concentrations remain positive).
- It writes out the detailed, non-truncated solution math directly to the `Solutions` document.
- It also reviews the question text and answer choices, ensuring quality.
- If a question contains a structural error (too easy, out of scope, etc), the **Solver** must flag it. The **Director** halts the chain, invalidates that specific question state, and routes it back to the **Brainstorm/Writer** step for a clean substitution run. If a question simply contains a syntax error, the **Director** should reroute the task to the **Writer** to fix the syntax.

### Step 4: Adversarial Quality Audit & Healing Loops (Reviewer & Director)
- **Reviewer** meticulously compares `Problems` against `Solutions` and checks strict compliance with the excluded topics list and with `references/STYLE.md`.
- ***Verbosity and unparallel answer choices are rejection reasons on their own***, even when the science is correct. A question that tests the right concept in the wrong voice is a failed question.
- **The Healing Loop Rule**: If a question contains a structural error (too easy, out of scope, etc), the **Reviewer** must flag it. The **Director** halts the chain, invalidates that specific question state, and routes it back to the **Brainstorm/Writer** step for a clean substitution run. If a question simply contains a syntax error, the **Director** should reroute the task to the **Writer** to fix the syntax.

### Step 5: Final Production Compilation (Compiler)
- **Compiler** collects the verified question structures.
- It formats according to the past test convention.
- It verifies that the entire document can compile via pdfLaTeX with zero environment bugs.
- ***Final gate***: run `python3 scripts/check_style.py <final packet>`. The packet is not deliverable while any ERROR remains. Compare the shape of the output against the real corpus with `python3 scripts/check_style.py 'references/past_packets/*.tex' --summary` — the generated packet's median stem and choice lengths should sit at or below the real ones.
- Once everything has been completed, delete all intermediate files ("Problems", "Solutions", "Outlines" documents).

---

## Output Standard Template

The **Compiler** must format the final payload using this structure:

```latex
[a full latex document, including preamble, the questions, and answers]
```

If the user does not have a TeX compiler on their computer, do not install any. Just output the TeX file, no PDF.

***CRITICAL: You MUST save ONLY the final PDF/TeX file in the user's Downloads folder ($HOME/Downloads). Do NOT save elswhere.***
