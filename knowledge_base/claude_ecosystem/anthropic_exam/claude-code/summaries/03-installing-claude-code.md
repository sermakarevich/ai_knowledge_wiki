# Lesson 3 — Installing Claude Code

**Video:** [Installing Claude Code](https://www.youtube.com/watch?v=0kILa02vKuI) · 3:01 · [transcript](../transcripts/03-installing-claude-code.txt)

## What this lesson does

A tour of all five surfaces and how to install each, closing with the question people actually ask:
which one should I use?

## Key points

**Terminal**

- macOS / Linux / WSL: a one-line `curl` install. Homebrew also works, but **does not auto-update**.
- Windows: PowerShell `Invoke-RestMethod`, CMD `curl`, or `winget` (again, **no auto-update**).
- After installing, `claude` should run; if not, restart the terminal. Start it in your project
  directory and go through setup: colour theme, then sign in with a Claude account (Pro, Max, Team,
  Enterprise) or an API key. Enterprise users should select the Enterprise option.
- **Whatever directory you run it in, it has access to that directory and all its subfolders.**

**VS Code** — Extensions panel → search "Claude Code" → the extension by Anthropic, with the blue
verification check. Restart if needed, then `Ctrl/Cmd + Shift + P` → "Claude Code: Open in New Tab" (or
click the Claude logo). The experience is close to the terminal, and you can opt out of the UI to use
the terminal experience inside the editor.

**JetBrains** — install the Claude Code plugin from the JetBrains Marketplace, restart the IDE, click the
Claude logo to open a pane that runs alongside your editor.

**Desktop** — after installing and signing into Claude Desktop, a **Code** tab appears at the top. It
looks like the chat side, but lets you work in a specific folder, change permissions, and even work in a
cloud environment.

**Web** — `claude.ai/code`, or the "Code" label in the sidebar. Similar to desktop, but **restricted to
GitHub repositories**.

## Which one to use

| Want | Choose |
|---|---|
| Cutting-edge features, least abstraction | **Terminal** — features ship there first |
| Claude wired into the editor | **VS Code** or **JetBrains** — nearly identical experience |
| Claude running in the background while you do other work | **Desktop** |
| Remote work through a GitHub repo (or parallel sessions) | **Web** |

The lesson's closing line is that however you use it is up to you — the surfaces are comparable, the
difference is how the work fits your day.

## If you remember one thing

Install into the **project directory**, because that is the scope of access you are granting — and
remember that Homebrew and winget installs will not keep themselves up to date.
