> [[index|Wiki]] | [[summary|Summary]]

# # Spec-Driven Development Stops Too Early — Beginner

## What is this about?

A spec is a written description of what to build.
A feature is one small working part of a program.
A project is the full set of features built together.
Many tools build one feature from a written spec.
Those tools work well for one feature at a time.
They do not write a plan for the whole project.
This article is about that missing project plan.
It says each feature can be correct on its own.
The full set of features can still fail to fit together.
The reason is simple.
No shared plan says what to build.
No shared plan says how the parts connect.
No shared plan says what to build first.
No shared plan says what will not be built.

## Why does it matter?

Problems show up after a few features are built.
Each feature may assume a different structure.
Structure means how parts are organized and connected.
Those different assumed structures then clash.
Work gets built in a poor order.
Two features may solve the same problem twice.
The goals of the project may shift over time.
The goals shift because they were never written down.
More computer memory does not fix this.
The tool still has no clear statement of the goals.
A list of rules also does not fix this.
Rules say what to avoid.
Rules do not say what to build.
Rules do not say in what order to build it.

## How does it work (in plain steps)?

The article suggests two levels of work.
Level one plans the whole project.
Level two builds one feature at a time.
Level one comes first.
It has three written documents.
First, write the Scope.
Scope means what will be built and what will not be built.
It also says who the work is for and why it matters.
Second, write the Architecture.
Architecture means the parts, the data, and the key choices.
It also lists the main risks.
Third, write the Implementation Plan.
An Implementation Plan is an ordered list of features.
It shows which features depend on which other features.
It marks which features come first.
Level two then builds each feature from that plan.
For each feature, follow four steps.
Step one is Specify.
Specify means write what this one feature must do.
Step two is Design.
Design means write how this feature will be built.
Step three is Tasks.
Tasks means a short list of small work items.
Step four is Implement.
Implement means write the code and check it.
Each document gets a strict review.
A helper writes the first draft.
The draft is checked against the earlier documents.
A review group reads it and finds problems.
A person then approves it.
Approval is locked with a code.
A code here means a short text made from the document.
If an earlier document changes, later approvals stop counting.
The later work must then be checked again.

## Where can this be used?

Use this method for larger new projects.
Use it when the list of features is not yet clear.
Use it when many features must work together.
Use it when order matters.
Do not use it for one small feature.
For one small feature, a full project plan is extra work.
For one small feature, just write the feature spec.
For a large project, the project plan saves rework.

## Conclusions & takeaways

Good work on single features is not enough.
A project also needs a clear written plan.
Write down what is included and what is excluded.
Write down the parts and how they connect.
Write down the build order.
Review each step with care.
Ask a person to approve each step.
When an early plan changes, recheck later work.
Skip this full method for very small tasks.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Spec | A written description of what to build |
| Feature | One small working part of a program |
| Project | The full set of features built together |
| Scope | A written list of what is included and excluded |
| Architecture | A written list of parts, data, and key choices |
| Implementation Plan | An ordered list of features to build |
| Specify | To write what one feature must do |
| Design | To write how one feature will be built |
| Approval gate | A step where a person must approve before work continues |
| Content hash | A short code made from a document to lock its approval |
