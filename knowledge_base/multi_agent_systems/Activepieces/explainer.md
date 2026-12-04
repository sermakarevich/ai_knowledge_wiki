> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# activepieces/activepieces — In Plain Language

## What is this about?

Activepieces is a free, open-source tool for connecting apps and automating work.

Think of it like Zapier, but with the recipe book left open for everyone to read and change.

The basic idea is simple: "when this happens, do that automatically."

For example: when someone fills in a form, save the answers to a spreadsheet and send a welcome email.

You build these automations by dragging boxes on a screen. Each box is one step.

One box might be "wait for a new email." The next might be "ask the AI to summarize it." The next might be "post it to Slack."

The small building blocks are called "pieces." Each piece connects to one outside service, like Google Sheets, Discord, or OpenAI.

There are more than 280 of these pieces, and about 60% were built by everyday users, not just the main team.

If a connection you need does not exist yet, you can build your own piece and share it with everyone else.

The project also has AI helpers built in. You can add a chat box, a form, an AI agent, or a human approval step right inside your automation.

Everything can run on your own computers, so your data never has to leave your building.

## Why does it matter?

Most companies waste hours copying information between tools by hand.

Automation tools fix that, but the popular ones are closed, expensive, and hard to extend.

Activepieces matters because it offers a different deal:

First, it is open. Anyone can see how it works, fix it, host it themselves, and add new connections without asking permission.

Second, it welcomes non-experts. A manager or assistant can build a workflow with clicks, while a programmer sets up the safe connections underneath.

Third, it is built for the AI era. Every connection can also be used as a tool by AI assistants like Claude or Cursor, which turns 280+ app connections into one giant toolbox for AI.

Fourth, it takes safety seriously. You can run it disconnected from the internet, control who sees what, track every change, and require a human to approve risky steps.

In short: less copy-paste work, lower costs, more control, and a path to let AI do routine tasks safely.

## How does it work?

Here is the journey of one automation, in plain terms:

1. You draw a flow. On a visual canvas, you line up steps: a starting event, then actions, branches ("if yes, do this; if no, do that"), loops ("repeat for each row"), and delays.

2. Something wakes it up. That can be a webhook (another app knocking on the door), a schedule, a form submission, a chat message, or a button press.

3. The back office takes over. A central server records your flow, saves each version, and puts new jobs in a waiting line so nothing gets lost when traffic spikes.

4. Workers do the tasks. Separate helper programs pick up jobs from the line and run each step one by one, safely separated from each other so one bad step cannot crash the rest.

5. Results and retries are tracked. Every run is logged with its inputs and outputs. If a step fails, it can retry by itself. If it needs a person, it pauses and waits for approval.

6. Connections stay safe. Passwords and keys are locked away with encryption. Teams only see their own projects. Outside access uses short-lived passes instead of shared passwords.

Under the hood there are three main parts: the click-and-drag website, the central organizer server, and the fleet of workers that run the steps.

Creators who want new connections write them in a structured, check-as-you-type language, test them on their own laptop with instant reload, and publish them to a shared library where everyone can install them with one click.

## Where can this be used?

Anywhere people repeat the same computer chores:

- Office admin: turn form answers into spreadsheet rows, calendar events, and follow-up emails without retyping.

- Support and sales: sort incoming messages with AI, draft replies, create tickets, and ask a human to approve refunds before money moves.

- Marketing: watch an RSS feed or social account, summarize new posts with AI, and queue them for review.

- Data cleanup: let non-programmers click "ask AI" inside a step to tidy names, translate text, or pull numbers out of messy notes.

- Approvals: pause a purchase, holiday request, or publish step until a manager clicks yes or no.

- AI assistants: plug the whole connection library into a chatbot, so "summarize my new invoices and file them" actually runs across Gmail, Drive, and accounting tools.

- Regulated or offline teams: hospitals, banks, and governments can host everything on their own servers, keep an audit trail, and block risky internet access.

- Product teams: embed the automation builder inside their own app, so their customers get workflows without leaving the product.

## Conclusions & takeaways

Activepieces is plumbing for busywork: simple on the surface, careful underneath.

Its strength is the combination of a friendly builder, a huge shared library of connections, AI-ready tools, and the freedom to self-host.

For a beginner, the takeaway is: you can automate a boring three-step chore in an afternoon without coding.

For a team lead, the takeaway is: let technical staff set up safe connections once, then let everyone else build freely.

For a programmer, the takeaway is: there is a clean, checked framework for adding connections, plus serious machinery for testing, scaling, and shipping safely.

For a cautious organization, the takeaway is: you do not have to trade convenience for control — you can keep data at home and still use modern AI automation.

The trade-off is the usual one for powerful open tools: you gain freedom and control, but hosting, updates, and scaling become your job unless you pay someone else to run it.

## Jargon decoder

| Term | What it really means |
|------|----------------------|
| Piece | A ready-made connector to one app or job, like "send a Slack message" or "add a spreadsheet row". |
| Flow | Your whole automation recipe: the ordered list of steps from trigger to finish. |
| Trigger | The starting bell that wakes up a flow, such as a new form entry or incoming message. |
| Action | One job inside a flow, such as saving a file or asking the AI a question. |
| Branch / Loop | Branch means "take this path or that path"; loop means "repeat this step for every item". |
| Human in the loop | The flow pauses and asks a real person to approve or fill something in before continuing. |
| Self-hosting | Running the software on your own computers instead of renting it from someone else. |
| Webhook | A web address your flow listens on, so other apps can tap it on the shoulder to start a run. |
| MCP toolkit | A standard plug that lets AI assistants discover and use each piece as one of their tools. |
| Worker | A behind-the-scenes helper that picks up waiting jobs and runs the steps one at a time. |
| Audit log | A tamper-friendly diary of who changed or ran what, and when. |
| Versioned flow | Every saved copy of your automation is kept, so you can see changes or roll back. |
