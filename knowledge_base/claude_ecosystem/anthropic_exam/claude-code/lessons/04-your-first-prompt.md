# Lesson 04 — Your first prompt

> **Video:** Your first Claude Code prompt — https://www.youtube.com/watch?v=gbetp6D7J_Q (2:27)  
> **Transcript:** `transcripts/04-your-first-prompt.txt`

*Source: https://academy.claude.com/courses/claude-code-101/your-first-prompt — retrieved 2026-10-22.*

---

You talk to Claude Code like you would any AI assistant. When entering your prompt, here are some things to consider that can both protect you and make things easier.

## Choosing a Permission Mode

You can choose how much oversight to keep while Claude works. Press `Shift + Tab` to cycle between modes.

- **Manual mode:** Claude asks permission each time it wants to edit a file or run a command.
- **Auto-accept mode:** File edits and common filesystem commands like `mkdir`, `mv`, and `rm` are automatically approved, but other commands still require your permission.
- **Auto mode:** Claude works without routine permission prompts while a background safety check screens most actions; when something is blocked, Claude usually finds a safer approach or asks you for the go-ahead.

There's no right or wrong answer — it's whatever you're comfortable with.

![Claude Code in auto-accept mode, reading files and working through a task](https://academy.claude.com/assets/media/03c5a203be29e0bc03bd7b3fd14794232c15a9a6e1ecf583dcf6372ead0afab5.jpg)

## Plan Mode

Within the `Shift + Tab` menu is **Plan Mode**. Plan mode takes your prompt, then reads files and runs shell commands to analyze your codebase and research your suggested implementation, without editing your source files. It will ask clarifying questions along the way, then return a detailed plan it can execute.

Plan mode is great for planning complex changes or doing a safe code review. Many times you'll be asking Claude to handle multi-step implementations toward a feature, and this is exactly where Plan Mode excels.

![Claude Code with plan mode on, showing the status bar indicator](https://academy.claude.com/assets/media/fb00d337c540c5c34581d96aeef29834c7ceb70bed2bec918a77d1043b310899.jpg)

## Example: Add a Dark Mode Toggle

Let's walk through an example. Say you have an application that needs a dark mode toggle. Open the root directory of your project and run `claude`. Press `Shift + Tab` until the status bar shows `plan mode on`, then write a prompt like:

My app needs a dark mode implemented across the entire app. Can you create a toggle switch on the header that allows a user to toggle between light mode and dark mode? I need you to find a good contrast color that works based on my existing light theme.

![Entering the dark mode prompt in Claude Code with plan mode enabled](https://academy.claude.com/assets/media/39b0125f002f95b0b05695f9426a1596afca1f307fa8458efb2d92e46661dac3.jpg)

Let Claude plan it out. After reviewing the plan, if it looks good, accept it and let Claude work through it — depending on your permission mode, it may check in with you along the way. At the end, you can see exactly what Claude did and how it reached its conclusions.

## Recap

When using Claude Code, try to be as descriptive as possible with your prompt. If you want to stay in the loop at every step, you can. Use Plan Mode to let Claude dig into the details of what you want to achieve before executing on any code.
