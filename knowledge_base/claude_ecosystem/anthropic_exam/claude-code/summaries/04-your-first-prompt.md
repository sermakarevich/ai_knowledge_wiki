# Lesson 4 — Your first prompt

**Video:** [Your first Claude Code prompt](https://www.youtube.com/watch?v=gbetp6D7J_Q) · 2:27 · [transcript](../transcripts/04-your-first-prompt.txt)

## What this lesson does

Takes you from an empty session to a finished feature: how to set the permission level, how to use plan
mode, and what a good first prompt looks like.

## Key points

**Choosing a permission mode** — press `Shift + Tab` to cycle. There is no right or wrong answer, only
what you are comfortable with:

| Mode | What is approved without asking |
|---|---|
| **Manual** | Nothing — Claude asks before each file edit and each command |
| **Auto-accept** | File edits, plus common filesystem commands (`mkdir`, `mv`, `rm`); other commands still need permission |
| **Auto mode** | No routine prompts, while a background safety check screens most actions; blocked actions usually become a safer route or a question to you |

**Plan mode** sits in the same `Shift + Tab` menu. It takes your prompt, reads files and runs shell
commands to analyse the codebase and research the implementation — **without editing source files** —
asks clarifying questions along the way, and returns a detailed plan it can then execute. It is the
right tool for complex changes, multi-step feature work, and safe code review.

## The worked example: a dark mode toggle

Open the project root, run `claude`, press `Shift + Tab` until the status bar reads `plan mode on`, and
write a prompt that states the goal **and the constraints**:

> My app needs a dark mode implemented across the entire app. Can you create a toggle switch on the
> header that allows a user to toggle between light mode and dark mode? I need you to find a good
> contrast color that works based on my existing light theme.

Let Claude plan, review the plan, accept it if it looks right, and let it work through the steps —
checking in along the way depending on your permission mode. At the end you can see exactly what it did
and how it reached its conclusions.

## Exercise

Do this on a real project of your own rather than reading it: pick a small user-facing change, run it in
plan mode, and **read the plan before approving**. The design point is that the prompt names the desired
outcome ("toggle in the header", "a good contrast colour based on my existing light theme") instead of
dictating implementation steps — Claude figures out where the theme lives.

## If you remember one thing

Be as descriptive as possible, and use **plan mode** to make Claude dig into what you actually want
before it touches code. Plan mode is the cheapest insurance in the product.
