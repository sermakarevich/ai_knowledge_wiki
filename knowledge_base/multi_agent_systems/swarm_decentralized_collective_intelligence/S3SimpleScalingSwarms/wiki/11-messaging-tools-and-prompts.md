> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Messaging tools and prompts
**In one sentence:** The harness defines message/read/notify/move/look tools with async immediate delivery plus identical prompts across conditions (minus messaging when off) that tell agents to share plans, questions, tentative ideas, dead ends, and checked results while labeling uncertainty and verification status.
## Key points
- `message(to, text)` sends plans, questions, tentative ideas, dead ends, or checked results to one available teammate or all, with immediate delivery, and sending does not read incoming messages or wait for replies.
- `read_messages()` reads explicitly received unread peer messages, returning up to 16 unread messages with their senders.
- `check_notifications()` checks unread message counts by sender without reading; the harness also pushes this tool's output on every arrival, but a notification is sent only when unread counts change and never includes message contents.
- Generation is requested in pieces of at most 1,024 tokens up to the agent's remaining allowance; a message arriving mid-generation is recorded immediately and its notification is appended as a tool output after the current request finishes, keeping the sampled prefix unchanged, while an idle recipient is woken with no synchronized notification rounds.
- An agent ending a response without a tool call becomes idle, spends no tokens, and resumes on new message arrival; exploration ends when any agent reaches the exit, while aggregation ends on final answers, spent allowance, full context, or all idle/finished, followed by one 1,024-token final-answer request.
- Messages go through a per-episode message board shared only by that episode's members, with broadcasts delivered to every teammate and each agent sampling from its own random stream.
- Prompts are identical across learners and evaluation conditions except messaging text and tools are removed when communication is off; aggregation prompts require sharing actual assignments, reading partners' messages explicitly, and associating each number with its sender, with shared team reward and at most 0.25 token-cost reduction.
---
## Tool definitions
| Tool | Verbatim definition |
|---|---|
| message(to, text) | "Send plans, questions, tentative ideas, dead ends, or checked results to one available teammate or all available teammates. Label uncertainty and verification status. Delivery is immediate. Sending does not read incoming messages or wait for replies; use read_messages when notified." `to` is a teammate's name or all. |
| read_messages() | "Read explicitly received unread peer messages." Returns up to 16 unread messages with their senders. |
| check_notifications() | "Check unread message counts by sender without reading messages." The harness also pushes this tool's output on every arrival. |
| move(room) (decentralized exploration) | "Walk through a door of your current room into the named adjacent room. Returns what you see there. Your position is private: moving never moves a teammate." |
| look() (decentralized exploration) | "Describe your current room again without moving." |

**Covers:** tool-definition block (chunk p.13 region)
## Generation and notifications
- Each agent generates until it emits a complete tool call, ends its response, or spends its allowance; response length is not otherwise limited.
- Messages arrive asynchronously at any time; partial tool calls are not executed and partial final answers are not graded.
- Notification example (verbatim):
      {"unread_by_sender": {"agent_17": 1}, "notice": "You have 1 unread message from agent_17.\nUse read_messages to read them; this notification does not mark messages as read."}

**Covers:** generation/notification mechanics section
## Idleness, termination, and messaging service
- Idle agents spend no tokens and resume when a new message arrives.
- Information aggregation final-answer prompt (verbatim): "Submit the sorted list of all four agents' numbers now. Reply with one line: #### followed by a JSON array of four integers in ascending order, retaining duplicates. The messaging phase has ended."
- Fixed-team runs reported here never add reminders or prompts to keep working.
- Each team attempt has its own board, so attempts at the same problem cannot see each other; a broadcast is delivered to every teammate.
- Sampling: each agent has its own random stream, so server request order does not change which tokens a given agent samples.

**Covers:** idleness/termination and messaging-service section
## Prompts (Appendix G)
- Information aggregation system prompt has five parts: (1) task statement requiring sharing actual assignments, explicitly reading partners' messages, associating each received number with its sender, collecting one number per agent, sorting with duplicates retained, with team reward if at least one final answer is correct; token-cost sentences ("Successful rewards are reduced by at most 0.25, in proportion to the tokens all agents generated divided by the team's total generation allowance. Failures pay no token cost, and a correct answer always earns more than a failure.") appear only when token cost is on, otherwise "there is no message-count or length reward." (2) communication guidance including "Distinguish verified facts from guesses. Read replies explicitly; sending does not read messages." (3) shared reward with no individual-correctness bonus. (4) agent name and shuffled teammates. (5) two example tool calls including broadcast "My private number is forty-two (42). Please share your own assignment." plus a read_messages call.
- First aggregation user turn (verbatim): "Solve this problem with your team: Four agents each have one private number, written in English. Find all four assigned numbers through communication and return their numeric values in ascending order. Include duplicates once per owning agent. You know only your own assignment; other agents do not know it unless you tell them. Final format: #### followed by a JSON array of four integers. Your private number: seventy-three."
- Decentralized exploration system prompt: shared collaboration prompt ("Choose whether communication will help this task... Share partial observations, tentative hypotheses, promising directions, counterexample candidates, failed attempts and dead ends, clearly distinguishing guesses from checked facts... Ordinary assistant prose is private: only calling message sends information."), followed by maze rules (move/look, private positions, dead-end definition, no move/message limit, short steps, waiting on ending without tool call), then name, teammates, and "Your generation allowance is 8192 tokens; your context window is 32768 tokens, including observations." Without communication this becomes "You explore independently. No messaging or shared notes are available."
- Harness rules (both tasks): notifications interrupt generation if needed and "Use read_messages when notified; do not repeatedly poll an empty inbox."; idleness rule: "A complete tool call runs immediately and you receive its result... If you end a response without a tool call or final answer, you become idle... Do not repeat statements merely to keep yourself active."

**Covers:** Appendix G prompts section (aggregation + exploration + harness rules)
