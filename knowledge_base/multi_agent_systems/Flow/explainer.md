> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# lmnr-ai/flow — In Plain Language

## What is this about?

In one sentence: this project is an open-source helper that lets a computer program use websites the way a person would — clicking, typing, and reading pages — so any website can be treated like a simple data service.

Think of it like hiring a very fast intern to do web chores for you.

You give it a plain instruction such as "go to a news site, find a post about AI, and summarize it," and it opens a real browser, looks at the pages, and does the steps itself.

It is called Index, and you can use it in three ways: a few lines of Python code, an interactive terminal chat (`index run`), or a hosted service that runs the browser for you.

It also comes with a built-in flight recorder: every action the agent takes can be watched and replayed later.

## Why does it matter?

Most websites do not offer a clean way for programs to get data.

Normally a developer must write custom code for each site — find the right buttons, fill the right forms, handle pop-ups — and fix it every time the site changes.

This project removes most of that hand-crafted work.

You describe the goal, and the agent figures out the clicks and reads.

Three things make that practical rather than just a demo:

- It sees the page, not just the code behind it. It uses models that can look at screenshots, so it can find buttons and forms the way you do.
- It returns tidy results. You can say "give me the title and summary" or "give me country, capital, and currency," and it hands back that neat shape instead of a pile of text.
- It can be checked and trusted. There are automatic tests that score whether it repaired messy data correctly and whether it extracted the right facts, plus a recording of what it actually did in the browser.

In short: less fragile web-scraping code, more "tell it what you want."

## How does it work?

The whole thing is a simple loop: look, think, act, repeat.

1. **Look at the page.** The browser takes a screenshot and lists what can be clicked or typed — buttons, links, text boxes, tabs, scroll position, and the current web address.
2. **Label everything.** Each clickable thing gets a number drawn on top of the screenshot, like stickers on a map, so the thinking part can say "click number 12" without confusion.
3. **Think of one step.** The language model sees the screenshots, the list of numbered items, and your original task. It answers in a strict format: what it is thinking, one single action (click, type, scroll, open a page, search, switch tabs), and a short summary.
4. **Do the action.** A controller carries out that one action in the real browser — for example, clicking the center of an item, typing text and pressing Enter, scrolling part of the page, going to an address, or opening a new tab.
5. **Check and continue.** The result (success, text that came back, or an error) is fed into the next round. The loop runs up to about 100 steps, or 500 in chat mode, until the agent calls a special "done" action with the final answer.

A few helpers keep this reliable:

- **Strict answer format.** The agent must reply with its thought, action, and summary wrapped in output tags. If the format is broken, a cleaner tries to fix stray characters, and if that fails, another model call repairs the text.
- **Memory of the conversation.** A message manager keeps the instructions, a few picture examples ("this is what a busy page looks like"), and the latest page state. Old screenshots are dropped so the conversation does not grow too large.
- **Choice of brains.** You can plug in different models — Gemini, Claude, OpenAI, Groq, and others — depending on whether you want speed, low cost, or extra care.
- **Your browser or a fresh one.** It can launch a clean browser, or connect to your own Chrome so you are already logged in to the sites you need.
- **Saved state.** The terminal version remembers logins and cookies between runs in a small local file, so you do not log in every time.

 Behind the scenes, releases are shipped automatically: pushing a version tag builds the package and uploads it, but only if the tag matches the version number in the project file.

## Where can this be used?

Anywhere someone today copies, checks, or fills things in by hand on the web.

- **News and research summaries.** Visit a news front page, find posts on a topic, and return titles plus short summaries.
- **Fact collection.** Open pages like country profiles and pull back neat rows: country, capital, currency.
- **Price and product checks.** Open a pricing page and summarize the tiers, or search for a product and read back details.
- **Repetitive form work.** Go to a page, click through steps, type into boxes, go back, switch tabs — the basic moves of office web work.
- **Hands-on help.** In chat mode you can interrupt, give a follow-up message, or hand control back to a person for passwords and puzzles the agent should not solve alone.
- **Production data feeds.** Run the same task on a schedule through the hosted service, and watch the recordings when something looks wrong.

What it is not for: secrets, logins you would not share with an assistant, or anything that needs a human decision. For those moments it has an explicit "give control to the human" step.

## Conclusions & takeaways

- Websites become usable by programs without custom code for each site: describe the task, get back structured data.
- The design is deliberately boring and sturdy: one action per turn, always check what happened, stop when done.
- Tidiness matters as much as clicking: strict output shapes, automatic repair of messy answers, and exact-match scoring keep results usable.
- Seeing beats guessing: numbered labels on screenshots plus the list of page items let the model point at the right thing.
- Observability is part of the product, not an extra: recordings and step-by-step traces make failures easy to review.
- For builders, the lesson is general: pair a capable model with a small set of well-described actions, a tight answer format, and tests — and even messy, changing websites become automatable.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Browser agent | A program that operates a web browser by itself: it looks at pages and clicks and types to finish a task. |
| Structured output | The answer in a fixed shape, like "title + summary" or "country + capital + currency," so other code can use it directly. |
| Playwright / CDP | Standard tools for steering a real browser from code; here they open pages, take screenshots, and perform clicks. |
| Controller and actions | The menu of moves the agent is allowed (click, type, scroll, open tab, search, done) and the part that carries the chosen move out. |
| LLM provider | The thinking service plugged in (Gemini, Claude, OpenAI, and similar); you pick one based on speed, price, and accuracy. |
| Screenshot with labels | A copy of the page with a number drawn on each button or box, so the model can say "click 12" clearly. |
| Message manager | The organizer that builds what the model sees each turn: instructions, examples, the task, and the latest page state. |
| Laminar observability | The flight recorder: it saves each step alongside the browser video so you can replay what the agent did. |
| Eval harness | An automatic quiz: it runs the agent on sample tasks (fix broken data, extract facts) and scores exact matches. |
| Mock provider | A fake stand-in for the thinking service used in tests, so checks run fast without calling a real model. |
| Storage state | The saved login memory (cookies and sessions) that lets the agent stay signed in between runs. |
| Serverless API | The hosted option: instead of running the browser yourself, you send the task and get back streamed updates and the final answer. |
