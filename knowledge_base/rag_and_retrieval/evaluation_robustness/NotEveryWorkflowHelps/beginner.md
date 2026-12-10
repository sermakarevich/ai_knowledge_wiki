> [[index|Wiki]] | [[summary|Summary]]

# Not Every Workflow Helps: Discover, Verify, and Assemble Workflows for Agentic RAG — Beginner

## What is this about?

This paper studies question answering systems.
A question answering system takes a question as input.
It returns an answer as output.
Some systems search documents before answering.
A search means the system looks up stored texts.
The found texts are called evidence.
Evidence means texts that may hold the answer.
A workflow means a set of allowed repair steps.
A repair step means an action that changes the evidence.
Examples are a new search or a check of claims.
The paper shows one workflow can help in one case.
The same workflow can harm in another case.
The outcome depends on the state of the evidence.
A state means a short report on the evidence.
The paper builds a method called REMEDY-RAG.
REMEDY-RAG means a three part method.
The three parts are Discover, Verify, and Assemble.
Discover means learn ideas from past runs.
Verify means test each idea with care.
Assemble means keep only ideas that pass the test.

## Why does it matter?

Many systems reuse the same workflow each time.
Reuse means use of one workflow for many questions.
This reuse can lower answer quality.
It can also raise cost.
Cost means time and computer work per question.
A repair that fills missing facts can help.
The same repair can add harm when facts are enough.
Harm means a wrong answer or wasted cost.
Past success does not prove future help.
A workflow can succeed often but add no gain.
Gain means improvement over doing nothing.
More search can also make bad evidence worse.
Bad evidence means texts that distract the system.
The system may then keep searching without progress.
These failures are hard to see from success rates.
Success rate means share of correct answers.
The paper gives a safer rule for reuse.
Use a workflow only where a test shows gain.
This rule raises quality and lowers cost.

## How does it work (in plain steps)?

Step one is first search.
The system takes the question.
It searches stored documents.
It keeps the top three texts.
Step two is evidence check.
The system scores four items.
Item one is relevance.
Relevance means how close the texts are to the question.
Item two is coverage.
Coverage means whether the texts support an answer.
Item three is contradiction.
Contradiction means whether texts disagree on key points.
Item four is confidence.
Confidence means whether the system can answer alone.
These four scores form the state.
Step three is Discover.
The system reads past runs.
It removes names and facts from those runs.
It keeps only general repair advice.
It groups similar advice into five workflows.
Step four is Verify.
The system compares each workflow with no action.
No action means use of default instructions only.
The test uses the same question and same first texts.
It measures change in quality minus cost.
Quality means share of correct word overlap.
The system groups states with similar gain.
Grouping uses a small decision tree.
A decision tree means a set of yes or no splits.
It forms eight groups.
Each group picks its best workflow or no action.
Step five is independent certification.
The system tests each pick on new questions.
It keeps a pick only if gain is clearly above zero.
Clearly means the lower bound stays above zero.
A lower bound means a cautious low estimate of gain.
Six groups pass this test.
Two groups fail this test.
Failed groups use no action.
Step six is Assemble.
The system stores the kept picks in a list.
The list links each group to one workflow or no action.
Step seven is use.
For a new question, the system does one first search.
It computes the state.
It looks up the list.
It follows the linked workflow or no action.
It does not change the choice later in that run.

## Where can this be used?

It can be used in document search systems.
These systems answer questions from stored texts.
It can be used in multi step search systems.
Multi step means more than one search per question.
It can be used for fact questions.
It can be used for questions that need two linked facts.
An example is a director and then the father of that director.
It can be used for noisy search results.
Noisy means many texts that distract the system.
It can be used when cost must stay low.
The method cut adaptation computer work by 80.1 percent.
It can be used for new topics without new training.
Training means change of system weights from data.
It can be used with larger systems.
The same list helped larger systems without change.
It can be used before further training.
Further training improved results more under the fixed list.

## Conclusions & takeaways

The same workflow does not help every time.
Evidence state decides whether help or harm follows.
Success rate alone does not justify reuse.
Paired tests show true gain over no action.
Paired means same question and same first texts.
Only certified links should be used.
All other cases should use no action.
This method reached 50.8 macro F1 on five tests.
Macro F1 means mean word overlap score across tests.
It beat a strong trained baseline at 49.7.
It used much less computer work.
Further training under the fixed list reached 53.3.
The list also helped new topics and larger systems.
The safe rule is simple.
Keep workflow structure across settings.
Recheck permission to use it when system or topic changes.

## Jargon decoder
| Term | Plain definition |
| --- | --- |
| Workflow | A set of allowed repair steps for one run |
| Evidence | Texts found by search that may hold the answer |
| Executor | The fixed program that reads evidence and answers |
| Retrieval | The act of searching stored documents |
| Coverage | Whether the found texts support an answer |
| Contradiction | Whether the found texts disagree on key points |
| Paired gain | Improvement of a workflow over no action on matched cases |
| Certification | A second test on new questions that keeps only clear gain |
