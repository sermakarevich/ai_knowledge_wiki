> [[index|Wiki]] | [[summary|Summary]]

# Unlocking the Embedding Potential of MLLMs through Causal Reasoning — Beginner

## What is this about?

This paper studies AI search systems.
They match a request to the right item.
The item can be a picture, a video, or a document.
An embedding is a list of numbers made from an input.
Close numbers mean close meaning.
The system compares numbers to rank items.
An MLLM handles text, images, video, and documents.
Some models write short steps before the final result.
These steps are called chain-of-thought.
That means written reasoning before the answer.
The paper asks if these steps help.
A step can sound sensible but not help.
It may even make the result worse.
The authors test each step by hiding it.
They check if the result gets better or worse.
They keep steps that help and remove others.
Important words then get larger learning updates.
Less important words get smaller updates.
The shortened system was faster and slightly more accurate.

## Why does it matter?

A sensible step is not always useful.
A useful step changes the final match.
A useless step only repeats facts.
A harmful step adds wrong or confusing detail.
Old training rewarded the whole answer at once.
Good and bad steps got the same reward.
The model could not tell them apart.
It could ignore steps and use only the input.
Then steps looked useful but did nothing.
Extra steps cost time and can mislead simple requests.
Checking each step shows its real effect.
Removing useless steps saves time.
Keeping useful steps can improve the match.
The gain was small and not equal for every task.

## How does it work (in plain steps)?

1. Start with a request and its correct match.
2. The correct match is the positive target.
3. Wrong matches are called negatives.
4. The model writes steps, then makes a final embedding.
5. Hiding means the model cannot use a step.
6. Hide one reasoning step at a time.
7. Measure closeness to the correct match.
8. This closeness is called positive alignment.
9. Steps with near-zero or harmful effects are candidates.
10. Try the least helpful candidates first.
11. Delete the chosen step from the reasoning.
12. The new reasoning must be shorter and still clear.
13. Small fixes may restore clear links.
14. Fixes must add no new facts.
15. Fixes must not restore deleted text.
16. Check the full new reasoning again.
17. The loss in closeness must stay very small.
18. The paper used a limit of 0.005 for that loss.
19. At most eight steps were removed per reasoning text.
20. Reject any edit that fails these checks.
21. Train the model on the shortened reasoning.
22. Training on correct examples is called fine-tuning.
23. Next, reward-based training begins.
24. This method is called GRPO in the paper.
25. GRPO tries several answers and scores each one.
26. Better answers get stronger encouragement.
27. Worse answers get weaker encouragement.
28. Noise means a small random change.
29. Add small random noise to the final embedding.
30. Measure which words most affect closeness.
31. Larger-effect words get larger updates.
32. Smaller-effect words get smaller updates.
33. Keep the update direction and average strength same.
34. Change only the share given to each word.
35. A token is a word or part of a word.
36. This share per token is called token-level credit.
37. Apply the same method to requests and targets.
38. Too much noise or removal made results worse.

## Where can this be used?

It can search pictures, videos, and documents.
It can work with text, image, or video requests.
Classification means naming the category of an image.
Tests covered classification of images.
Tests covered questions about images.
Tests covered finding a named object in an image.
Retrieval means finding and ranking matching items.
Tests covered video classification and retrieval.
Tests covered search in visual documents.
Visual documents are pages with text and layout.
It may help where reasoning must stay short.
It may help where speed matters.
Another method still led some video tasks.
Another method still led some document tasks.

## Conclusions & takeaways

Sensible words do not prove a step helps.
A step helps only if hiding it changes the result.
Many steps had near-zero effect.
Some steps harmed the correct match.
Guided removal scored 62.9 in one training test.
Standard training scored 62.8.
Random removal scored 60.8.
Matching credit to the right words mattered.
Shuffled credit made results weaker.
MMEB-V2 is a large image, video, and document test.
The small model scored 64.4 on MMEB-V2.
The larger model scored 68.1 on MMEB-V2.
These were the highest scores in their size groups.
MRMR is a test of harder reasoning search.
The larger model scored 50.4 on MRMR.
That was 0.2 points above one rival model.
The paper reports 0.9 points over equal-credit GRPO.
Equal credit means every word got the same update.
Encoding time means time to make the embedding.
The final model used 16.1% less encoding time.
The gains were small and uneven.
Examples do not prove better final ranking.
Keep steps with a measured helpful effect.
Remove steps with no measured effect.

## Jargon decoder

| Term | Plain definition |
|---|---|
| MLLM | A model that works with text, images, video, and documents. |
| Embedding | A list of numbers that represents the meaning of an input. |
| Multimodal | Using more than one input type, such as text and images. |
| Retrieval | Finding items that match a request and ranking them. |
| Chain-of-thought | Short written steps produced before the final result. |
| Causal | About cause and effect, tested by changing one part. |
| Token | A word or a part of a word used by the model. |
| Positive target | The correct item that should match the request. |
| Alignment | How close the result is to the correct target. |
| Fine-tuning | Extra training on examples to teach a specific behavior. |
| GRPO | Training that tries several answers and rewards better ones. |
| Benchmark | A fixed test set used to measure performance. |
