---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Explore the context window - Claude Code Docs

### Q1. What already sits in Claude Code's context window before you type your first prompt?
> [!tip]- Answer
> CLAUDE.md, auto memory, MCP tool names and skill descriptions load at startup. AGENTS.md files can load too, and an output style or `--append-system-prompt` text may add more. See [[wiki/01-context-window|Context Window]].

### Q2. Why is delegating research to a subagent good for your main context?
> [!tip]- Answer
> The subagent reads files in its own separate context window, so big file contents never enter yours. Only its summary and a small metadata trailer come back. See [[wiki/01-context-window|Context Window]].

### Q3. After compaction, which content is re-injected from disk and which is only reloaded on demand?
> [!tip]- Answer
> Project-root CLAUDE.md, unscoped rules, auto memory and the plan-mode plan are re-injected from disk. Rules with `paths:` frontmatter and nested CLAUDE.md files reload only on demand, when a matching file is read again. See [[wiki/01-context-window|Context Window]].

### Q4. How does compaction treat files Claude previously read or edited?
> [!tip]- Answer
> Claude Code re-reads up to five files, most recently modified first. A file over 5,000 tokens comes back only as a path reference ("Referenced file" rather than "Read"). See [[wiki/01-context-window|Context Window]].

### Q5. What are the caps on invoked skills after compaction, and how should you write SKILL.md because of them?
> [!tip]- Answer
> Each skill is capped at 5,000 tokens and all skills together at 25,000; the oldest are dropped first. Truncation keeps the start of the file, so put the most important instructions near the top. See [[wiki/01-context-window|Context Window]].

### Q6. Name four ways you can steer or relieve a filling context window.
> [!tip]- Answer
> Use `/compact <focus>` to choose what the summary keeps, `/rewind` with Summarize to compact part of the conversation, and `/autocompact <tokens>` to compact earlier. `/clear` between unrelated tasks and subagents for large reads also help. See [[wiki/01-context-window|Context Window]].

### Q7. Why might a rule you wrote stop being followed after compaction, and how do you fix it?
> [!tip]- Answer
> A rule with `paths:` frontmatter loads into message history when its trigger file is read, so compaction summarizes it away. To make it persist, drop the `paths:` frontmatter or move it to the project-root CLAUDE.md. See [[wiki/01-context-window|Context Window]].

### Q8. Evaluation: You have a long session with a critical rule and several big skills. What would you change before the window fills?
> [!tip]- Answer
> Move the critical rule into project-root CLAUDE.md (or unscoped rules) so it is re-injected from disk. Put key instructions at the top of each SKILL.md and keep skills under the caps. Run `/compact <focus>` at a natural break and delegate big reads to subagents; check the result with `/context`. See [[wiki/01-context-window|Context Window]].
