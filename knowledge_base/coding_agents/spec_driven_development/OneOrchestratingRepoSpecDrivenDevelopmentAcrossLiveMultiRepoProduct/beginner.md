> [[index|Wiki]] | [[summary|Summary]]

# MediumOne Orchestrating Repo: Spec-Driven Development Across a Live Multi-Repo Product | by Provectus | Provectus Articles | Medium — Beginner

## What is this about?

This article is about a team building one product.
The product has several parts.
Each part is called a service.
A service is one piece of the product that can run on its own.
Examples are the website, the phone app, and the data service.
Each service stores its code in its own repo.
A repo is a folder that stores code and its past changes.
A change often touched many services at once.
The team had trouble keeping all the parts in sync.
They made one shared repo for shared plans.
A shared plan describes what to build for the whole product.
The shared repo does not replace the service repos.
It sits next to them and holds shared work.
The team also uses an assistant.
An assistant is a software tool that helps write and check code.
Both people and the assistant read the same shared plans.

## Why does it matter?

Small changes used to take a lot of time.
People had to search many places for facts.
Facts lived in tickets, chats, and old notes.
A ticket is a short written request for work.
No one saw the full plan in one place.
Work stopped while one person waited for another person.
New workers needed one or two weeks to start.
New workers now can start in one day.
One worker can now finish one change from start to end.
A change that touches four repos is faster to send.
Sending used to take about thirty minutes.
Sending now takes less than one minute to confirm.
Plans are also easier to check.
Each plan states how to test the work.
Tests show if the work meets the plan.

## How does it work (in plain steps)?

Step one: write a spec.
A spec is a short text that says what users should get.
It lists clear yes or no checks.
Step two: write a tech plan.
A tech plan says how the team will build the spec.
It names which services will change.
Step three: write a task list.
A task list splits the work into small steps.
Each step fits into one work sitting.
Step four: build the work.
The worker does one small step at a time.
The worker follows the spec and the tech plan.
Step five: verify the work.
Verify means check the work against the spec checks.
Write down the check result.
Each step is saved as a simple text file.
The next step reads the last file.
Nothing important stays only in chat.
The team stores shared setup in the shared repo.
A setup script is a file that prepares all the code at once.
A new worker copies the shared repo.
Then the worker runs the setup script.
The script copies each service into one work folder.
Each service still keeps its own history.
Each service still keeps its own release steps.
One send command sends work in all services.
A send command creates one request per changed service.
A request is a formal ask to add changed code.
A worker reviews each request before it is sent.

## Where can this be used?

Use it when one product has many services.
Use it when one change often touches many services.
Use it when the team uses an assistant each day.
Use it when service borders stay the same for some time.
Use it when all workers may see all services.
Do not use it for only one service.
Do not use it when the team does not use an assistant.
Do not use it when services are being split or merged now.
Do not use it when some workers must not see some services.
It fits teams that keep a live product running.
A live product is a product that real users use now.
It fits teams that add shared plans over time.
Start with plans in one service.
Add the shared repo only when one service is not enough.

## Conclusions & takeaways

Write the plan before you write the code.
Keep shared plans in one shared repo.
Keep service code in its own repo.
Let people and the assistant read the same plans.
Break work into spec, tech plan, task list, build, and check.
Save each step as a text file.
Check each change against clear checks.
Send changes in all services with one reviewed step.
One person can then own one change fully.
Starting new work becomes faster.
Sending work becomes faster.
Checks become clearer.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Service | One piece of the product that can run on its own |
| Repo | A folder that stores code and its past changes |
| Spec | A short text that says what users should get |
| Tech plan | A text that says how the team will build the spec |
| Task list | Work split into small steps for one work sitting |
| Verify | Check the built work against the checks in the spec |
| Assistant | A software tool that helps write and check code |
| Setup script | A file that copies code and prepares it to run |
| Request | A formal ask to add changed code to a repo |
| Live product | A product that real users use now |
