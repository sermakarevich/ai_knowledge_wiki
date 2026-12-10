> [[index|Wiki]] | [[summary|Summary]]

# Nanolize Code with Agents — Beginner

This guide explains Nanolize in plain words.
Each sentence is short.
Each sentence holds one idea.

## What is this about?

A repository is a folder of code for one project.
An agent is a computer program that uses a model to do coding tasks.
A token is a small piece of text that a model reads.
Many projects grow large over time.
New features are added.
Old code stays in place.
The code becomes hard to read.
Nanolize is a system that makes a smaller copy of a project.
The small copy keeps the same behavior.
Behavior means what the code does for the user.
The small copy is called a nano repository.
A nano repository is a small copy with only needed parts.
Nanolize builds this small copy from nothing.
It does not edit the old files in place.
It checks that the new copy acts like the old copy.

## Why does it matter?

Large code is hard for people to read.
Large code is slow for people to change.
Large code costs more when agents use it.
Agents must read many tokens to understand code.
More tokens means more cost.
More tokens means more time.
Small code is easier to read.
Small code is faster to check.
Small code lowers cost for agents.
Nanolize reduced code size by about half in tests.
It kept behavior the same.
It passed all kept checks in its tests.
Agents then used about one third fewer tokens on later tasks.

## How does it work (in plain steps)?

Step 1: List what the project can do.
Step 2: Let the user pick what to keep.
Step 3: Write down what the kept parts must do.
Step 4: This written record is called a specification.
Step 5: A specification is a list of inputs and expected outputs.
Step 6: Save behavior checks based on the old code.
Step 7: A behavior check is a test of what code does.
Step 8: Lock these checks so no one can change them.
Step 9: One worker writes the new code.
Step 10: This worker is called the author.
Step 11: The author cannot see the checks.
Step 12: Another worker prepares the checks.
Step 13: This worker is called the test designer.
Step 14: The test designer cannot see the new code.
Step 15: This separation is called a firewall.
Step 16: A firewall is a strict block between two workers.
Step 17: The block stops copying answers from checks.
Step 18: The block stops changing checks to pass.
Step 19: A checker program runs the locked checks on the new code.
Step 20: This checker program is called the verifier.
Step 21: The verifier only reports pass or fail.
Step 22: If checks fail, the author fixes the new code.
Step 23: Every fix is tested again.
Step 24: The final small copy is delivered with a report.

## Where can this be used?

It can be used on old Python projects.
It can be used on projects in other languages.
Tested languages include C and C++.
Tested languages include Rust and Go.
Tested languages include JavaScript and TypeScript.
It can keep a whole project.
It can keep only selected features.
It can remove features the user does not need.
It can clean projects with many unused options.
It can help before agents do later work.
Later work includes reading code.
Later work includes fixing faults.
Later work includes adding changes.
Later work includes running the project.

## Conclusions & takeaways

Old projects grow large and hard to use.
Editing files in place keeps old structure.
Building again from a clear list allows simpler structure.
Locked checks protect correct behavior.
Separation of workers protects honest results.
Tests in this work show large size drops.
Tests in this work show behavior is kept.
Smaller code lowers later cost for agents.
The main idea is simple.
Build small again.
Keep what matters.
Check every step.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Repository | A folder of code for one project |
| Agent | A computer program that uses a model to do tasks |
| Token | A small piece of text that a model reads |
| Nano repository | A small copy of a project with only needed parts |
| Specification | A written list of what kept parts must do |
| Behavior check | A test that checks what code does for the user |
| Firewall | A strict block that keeps writing and checking separate |
| Verifier | A checker program that runs locked checks and reports pass or fail |
| Baseline | Saved outputs from the old code used for comparison |
| Repair | Fixing new code after a failed check and testing again |
