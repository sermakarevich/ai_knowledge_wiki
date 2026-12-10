> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Comments (2)

**In one sentence:** Two readers confirm the article's core ideas: a coordinator following a specialist's wrong advice is a common failure that only whole-episode grading reveals, and separating answer quality from workflow compliance plus deliberately failing runs makes evals trustworthy.

## Key points
- Rishita Sharma says a coordinator following a specialist's wrong advice is the failure they hit most often.
- Each agent looked fine when tested alone, yet the final answer was wrong because of what got passed between agents.
- Grading the whole episode instead of only the last message is what showed Rishita where the system broke.
- Rishita asks an open question: how many reviewed cases were needed before the judge felt calibrated enough to trust? The chunk gives no answer.
- netproxy calls out grading answer quality and workflow compliance separately, because a pass rate can hide an expensive or non-compliant path.
- netproxy finds the section on deliberately failing runs useful: "seeing how an eval breaks is the fastest way to trust it."
- The blog page lists the post as Oct 2, 2026, 18 min read, 133 views, from "Latent Thoughts" (2 posts).

---

## Comment 1: Rishita Sharma (9m ago)
> "The bit about a coordinator following a specialist's wrong advice is the failure I hit most. Each agent looked fine when I tested it alone, and the final answer was still wrong because of what got passed between them. Grading the whole episode instead of the last message is what finally showed me where it broke. How many reviewed cases did you need before the judge felt calibrated enough to trust?"

- Failure: coordinator follows a specialist's wrong advice.
- Single-agent tests passed; the fault lay in the hand-off between agents.
- Fix that worked: grade the whole episode, not the last message.
- Question to the author: number of reviewed cases needed to calibrate the judge (unanswered in the chunk).

## Comment 2: netproxy (6h ago)
> "Good walkthrough. The point about grading answer quality and workflow compliance separately stood out — it's easy to trust a pass rate without noticing the agent took an expensive or non-compliant path to get there. The section on deliberately failing runs is useful too; seeing how an eval breaks is the fastest way to trust it."

- Two separate grades: answer quality and workflow compliance.
- Risk of a single pass rate: the agent may reach it via an expensive or non-compliant path.
- Deliberately failing runs show how an eval breaks, which builds trust in it.

## More from this blog
| Item | Value |
|---|---|
| Post date | Oct 2, 2026 |
| Length | 18 min read |
| Count shown | 133 |
| Blog | Latent Thoughts (2 posts) |

Blog description: "Practical, hands-on articles about AI engineering, cloud architecture, and software development. Through reproducible experiments, working code, and real-world examples, I explore how to build, evaluate, and operate AI-powered applications."

**Covers:** Comments (2) section and "More from this blog" footer
