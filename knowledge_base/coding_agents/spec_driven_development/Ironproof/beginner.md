> [[index|Wiki]] | [[summary|Summary]]

# IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking — Beginner

This guide explains the work in plain words.
Each sentence has one idea.

## What is this about?

COBOL is an old computer language.
Many banks and offices still use it.
Python is a newer computer language.
Many people can read Python today.
A program is a list of steps for a computer.
An input is data given to a program.
An output is a result made by a program.
Translation means rewriting a program in another language.
Transpilation means translation done by fixed rules.
Checking means testing if two programs agree.
Equivalence means two programs give the same outputs.
Equivalence checking means testing for same outputs on same inputs.
SMT is a math method for checking many inputs at once.
Z3 is a computer tool that does SMT checks.
This work builds a tool called Ironproof.
Ironproof rewrites old COBOL programs into Python programs.
Ironproof then uses Z3 to test if the two agree.
The test uses 2,345 small programs.
All 2,345 programs could be read by the tool.
Python was made for 1,945 programs.
Only 782 programs could be checked by Z3.
Of those 782, 606 were found to agree.
No checked program was found to disagree.
The rest were outside what Z3 can test.

## Why does it matter?

Old COBOL programs still do important work.
They compute money, taxes, and records.
People want to move them to Python.
A small change can cause a wrong amount.
Normal tests can miss the wrong amount.
Normal tests only try a few inputs.
One example used income tax.
Three test incomes gave correct tax.
One exact income gave a wrong tax.
The error was 15,356 in tax amount.
Z3 found that exact income.
Z3 can try many inputs without running each one.
This helps find rare errors.
It helps keep money amounts correct.
It also shows a clear proof when outputs agree.

## How does it work (in plain steps)?

Step 1 reads the COBOL program.
It fixes the text layout.
It finds names and number shapes.
A PIC clause is a rule for number shape.
It states how many digits a field can hold.
Step 2 makes a clean list from the COBOL steps.
Step 3 writes Python from that clean list.
The rules for writing are fixed.
Python numbers keep exact decimal places.
Step 4 turns both programs into math rules.
Both sides use the same inputs.
Step 5 asks Z3 if outputs can differ.
A certificate is a written proof of agreement.
Z3 gives a certificate when no input causes a difference.
A counterexample is one input that shows a difference.
Z3 gives a counterexample when it finds such an input.
Step 6 saves the result for each program.
Results are agree, partly agree, or not checked.
A partly agree result means some outputs were not checked.
A not checked result means the tool stopped early.
The tool refuses to write Python when names do not fit.
The tool also skips file reading and data-base steps.
It skips repeated steps called loops.
These steps are left for future work.

## Where can this be used?

Banks can use it for small math programs.
Offices can use it for tax rules.
Teams can use it before replacing old code.
They can check interest math.
They can check pay math.
They can check price math.
They can find number shape risks.
Overflow means a number too large for its field.
The tool has a separate check for overflow.
It found overflow risk in 167 of 754 programs.
It cannot yet check large business programs.
Large programs read files.
Large programs use data bases.
Large programs use many loops.
Only small math parts can be checked today.

## Conclusions & takeaways

Ironproof checks Python made from COBOL.
It uses fixed rules and a math checker.
It works well on small math programs.
It proved 606 of 782 checkable programs.
It is weaker on programs written by others.
It proved 153 of 291 such programs.
It does not prove most large business programs.
A proof means the Python matches the clean list.
A proof does not mean the clean list matches real use.
Future work must test against real COBOL runs.
Future work must model number limits better.
Future work must handle loops and file steps.
The main lesson is narrow but clear.
Math checking can catch rare errors.
Math checking can give clear proofs.
It is not yet a full move from COBOL to Python.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| COBOL | An old language used for bank and office work |
| Python | A newer language that many people read today |
| Transpilation | Rewriting a program by fixed rules |
| Equivalence checking | Testing if two programs give same outputs |
| SMT | A math method for checking many inputs at once |
| Z3 | A tool that runs SMT checks |
| Certificate | A written proof that outputs agree |
| Counterexample | One input where outputs do not agree |
| PIC clause | A rule for how many digits a field holds |
| Overflow | A number too large for its field |
| Benchmark | A fixed set of programs used for testing |
