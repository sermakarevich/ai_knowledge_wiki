> [[index|Wiki]] | [[summary|Summary]]

# Letting Models Manage Their Own Context: Where We Stand — Beginner

## What is this about?

This report is about computer helpers that do long tasks step by step. A helper here is a program that can read files, search documents, run code, and write answers. Each time the helper acts, the system stores what happened.
That stored record includes the request, the actions taken, the results seen, and the replies written. Over a long task, that record becomes very large. The helper can only look at a limited amount of stored text at one time. When the record becomes larger than that limit, something must be shortened.
The usual method is a fixed rule in the surrounding program. When the stored text reaches 80 percent of the limit, the program shortens the older part. It keeps the first instructions and the 10 most recent records exactly as they are. It replaces the middle part with a short written summary.
The report tests a different method. In the new method, the helper itself decides when to shorten the record and what to shorten. The helper sees a number that shows how much of the limit is now used. It is told to think about shortening only after use reaches 85 percent of the limit. It receives a warning when the limit is close.
When it chooses to act, it picks a start point and an end point in the record and writes a summary to replace that part. The replaced part is not deleted. It is stored apart and can be read again by its label if needed.
The report compares these two methods on two kinds of work. One kind is document research: answer 90 questions by searching and reading many stored documents. The other kind is data and code work: take part in 22 data science contests by checking data, writing code, and testing results. The tests use limits from 8,000 to 512,000 counted word pieces. A small limit forces the helper to shorten its record many times.

Four named helpers were tested: GPT-6.1 Sol, Kimi K3, DeepSeek V4 Pro, and Claude Opus 5.5. All four received the same controls and the same written guidance.
The gains were largest at small limits, where shortening had to happen many times. At very large limits, the two methods often reached close results because shortening was rarely needed.
On document questions, two helpers scored above the fixed-rule method at small limits. On data science contests, the gain was smaller and was found only at the smallest limits, likely because those tasks needed less stored text.
Helpers used the same controls in different ways. Three helpers shortened the record in 42 to 53 percent of tasks. One helper shortened the record in only 4 percent of tasks. The amount shortened in one step also differed across helpers.

## Why does it matter?

Long tasks need old facts to stay available. Fixed rules can remove facts that are still needed. When needed facts are removed, the answer is more often wrong. Letting the helper choose can keep the facts that matter for that task.
The report finds better results with the same limit when the helper uses the controls well. One helper improved from 21 percent correct to 56 percent correct at a limit of 32,000 on document questions. That is a large gain with no extra training of the helper.
Good choices can also reduce the total amount of text the system must read. One helper read 36 million counted word pieces instead of 62 million and still scored slightly higher. That is 41 percent less reading for a slightly better result. At a limit of 64,000, the same helper read about 11 percent less text while scoring higher, 57 percent correct against 52 percent correct.
Not every helper saved reading work in this way. One helper scored much higher with about the same amount of reading. Shorter text does not always mean less computing work. After an edit, current serving software often repeats work for text that did not change. That is why the reuse test in the report matters.
The report also shows a way to lower computing work. After a shortening edit, present systems often do the same reading work again for text that did not change. A test change reuses stored work for the unchanged text after the edit. That test change cut repeated reading work by 4 to 15 percent per request. The results stayed about the same.
This matters because long helper tasks cost time, money, and energy. Better shortening means more correct answers and less wasted work.

## How does it work (in plain steps)?

The new method runs as follows.

1. Start a task with a set limit on how much stored text can be sent at one time.

2. Do one action, such as search a document or run a piece of code, and add the action and its result to the stored record.

3. Check the number that shows how much of the limit is now used. If use is below 85 percent, keep working without shortening.

4. If use is at or above 85 percent, read the stored record and decide whether to shorten now or later.

5. To shorten, choose which numbered records to replace, and write a short summary that keeps names, numbers, decisions, and open questions from those records.

6. Send a shorten request with the start number, the end number, and the summary text. The system replaces that part of the record with the summary.

7. The system stores the replaced records apart under their old labels. Continue the task with a shorter record.

8. If a fact from the replaced part is needed later, read it back by its old label. If a warning says the limit is near, either shorten now or give a final answer based on what is stored.

The fixed-rule method is simpler. The surrounding program watches the amount used. At 80 percent of the limit, the program itself picks the older part to replace. The helper only writes the summary and does not choose the timing or the part.
Helpers behave in different ways with the same controls. Some helpers shorten the record in about half the tasks. One helper almost never used the controls. Some shorten a large amount at once, others shorten a small amount. Some shorten very early, when much space is still free, and then score lower. Clear timing guidance helped helpers wait until shortening was needed.
Good use includes checking before acting. One helper read the control guide in 69 percent of cases before shortening. Another helper looked back through its stored record first in 46 percent of cases. One helper shortened at once in 49 percent of cases without such checks.
Good use also includes reading back what was stored apart. One helper read back stored-apart facts after 19 percent of shortenings. Two other helpers did so after 7 percent and 3 percent of shortenings. This shows care in keeping facts that can be found again.
Timing guidance matters. With the 85 percent guidance, most helpers waited until use was near that level. Without that guidance, some helpers shortened much earlier. One helper moved from 84 percent to 29 percent. Another moved from 83 percent to 40 percent. Without guidance, two helpers scored about 8 points lower at limits of 128,000 and above.

## Where could this be used?

This method could be used where work takes many steps and the record becomes large.

Document research is one use. A helper searches many files, reads parts of them, and must keep the useful facts until the final answer.

Data science work is another use. A helper checks data, writes code, sees errors, changes the code, and must remember what was tried and what worked.

Software repair work is another use. A helper reads code, runs tests, changes files, and must keep track of causes and fixes.

Any helper that runs for a long time could use this. This includes the coding tasks named in the report, where the helper must track changes and test results across many steps.
The serving software that runs helpers could also use the reuse idea. When only one part of the stored text changes, the system can reuse stored work for the part that did not change. That can lower computing work for each request.
Future work will need helpers that are trained to make good shorten decisions. It will also need serving software that supports these edits in a direct way.
The evidence has limits. Document research used 90 questions and data contests used 22 contests, so small gaps may not be firm. The reuse test used one open helper and one serving program, and it measured repeated reading work rather than full time or full cost.
The report points to joint work: train helpers to manage stored text well, and build serving software that keeps the savings from those edits.

## Key terms

| Term | Plain definition |
| --- | --- |
| Model | The computer program that reads text, decides the next action, and writes text in reply. |
| Helper | The full working setup: the model plus the tools it can use, such as search, file reading, and code running. |
| Context | All the text the model looks at in one step: instructions, past actions, past results, and the current request. |
| History entry | One stored item in the record, such as one action, one result, or one reply. |
| Limit | The largest amount of text, counted in word pieces, that can be sent to the model in one request. |
| Compaction | Replacing a chosen part of the stored record with a shorter summary to free space under the limit. |
| Summary | A short text that keeps the needed facts from a longer part of the record. |
| Harness | The surrounding program that runs the helper, stores the record, and applies fixed rules. |
| Archived record | A history entry that was replaced by a summary but kept apart so it can be read again. |
| Usage number | A shown number that states how much of the limit is now used. |
| Input word pieces | The counted small parts of words sent into the model; the report uses this count to measure reading work. |
| Stored work reuse | Using saved past computing results for text that did not change, instead of doing the same work again. |
