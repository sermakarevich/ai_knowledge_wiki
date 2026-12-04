> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# The Router Within: Eliciting Native Skill Routing from a Frozen LLM — In Plain Language

## What is this about?

Imagine an AI assistant that can do many jobs — fill PDF forms, migrate code,
search memories — because it can load small instruction packs called skills.

Each skill is a document with a name, a short description, and a longer body
of instructions, scripts, and reference material.

When a new task arrives, the assistant must pick the right skill from a library
that can hold tens of thousands of entries.

This paper says: the frozen assistant model already knows which skill fits,
hidden inside its own intermediate thinking states.

Its proposed router, Gavel (Glance And Verdict from a frozen LLM), reads that
hidden signal with only two small trained maps — about 7.9M parameters on a
32B model — and no skill text in the conversation until one skill is chosen.

## Why does it matter?

Picking the right skill is load-bearing: a good skill helps a lot, while a
wrong skill leaves the assistant worse off than using no skill at all.

The two common designs both have a weakness.

Preloading every skill name and description into the prompt crowds the context,
and accuracy falls as the library grows.

Sending selection to a separate search model keeps the context clean, but that
outside model judges tasks less well than the assistant itself, especially in
messy multi-step conversations, and it never improves when the assistant does.

Gavel tries to get the best of both: decide with the assistant's own judgment,
but outside its limited context window.

The reported payoff is large: up to 13.4 points ahead on written tasks and up
to 21.9 points ahead mid-conversation, plus a small 32B model with Gavel
loading the right skill more often than far larger frontier models.

## How does it work?

Think of Gavel as a quick glance followed by a careful verdict.

First, at install time, each skill is run through the frozen model once, and a
compact bank of keys is saved — one per skill token, then thinned so near-
duplicates are removed.

At task time, each task word is turned into a query with the second map, and
it votes for the few skills it matches best.

Only a handful of decisive words matter, so the rest cannot drown them out,
and recent messages count more mid-conversation.

That glance ranks the whole library cheaply, using states the model computes
while doing its normal work.

Then the verdict re-reads only the shortlist — about nine candidates — with
the model's full attention.

It asks two plain questions: does this skill make the task easy to predict,
and does the model answer "yes" when asked directly if the skill fits?

The three scores are added together as a team of experts, so any one of them
can veto a candidate the other two merely tolerate.

Training happens once on synthetic task-and-skill pairs; after that, new
skills cost one install pass and no retraining, and other libraries work with
no extra tuning.

A small gate watches the live rollout and fires the router only at the moment
of need; if even the winner looks unfit, Gavel loads nothing.

## Where can this be used?

Any assistant that keeps a growing folder of skills, tools, or playbooks and
must choose one per task without stuffing them all into the prompt.

Examples from the paper's live demos: filling a W-4 form with a PDF tool skill,
migrating an endpoint to a new SDK, editing a PDF after new evidence arrives,
and hardening a connector package with two skills in one session.

The same pattern could extend to picking tools, memories, or server actions
from the model's own states, and it fits a cloud setup where the provider
hosts the two small maps beside the model it already serves.

It helps most where context is noisy — long chats, tool outputs, half-formed
agent plans, or recovery after a wrong skill was tried.

## Conclusions & takeaways

The core claim is simple: skill-routing ability is already inside the frozen
model, and a tiny learned read-out is enough to put it to work.

That read-out beats bigger outside pipelines, survives noisy context better,
and gets stronger as the backbone model gets stronger.

The cost stays small: the shortlist costs one sweep over the saved banks, and
each firing costs a few short off-path checks that never enter the chat.

The open question the authors leave: if this works for skills, can the same
trick route tools, memories, and other things an agent must choose between?

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Skill | A reusable instruction pack the assistant can load for one job |
| Frozen LLM | The assistant model, used as-is with no retraining |
| Glance | The cheap first pass that ranks every skill from hidden states |
| Verdict | The careful second pass that re-checks only the shortlist |
| Query and key maps | The only two trained parts; they translate tasks and skills into comparable codes |
| Product of experts | Adding the three scores so each one can veto a weak pick |
| Epsilon-cover | A thinning trick that keeps one example per group of near-identical skill tokens |
| Mid-rollout routing | Choosing a skill in the middle of a live multi-step task |
| Gate | A small watcher that decides when a skill is actually needed |
| Adjudicated score | Credit given when the picked skill works, even if it is not the labeled gold |
