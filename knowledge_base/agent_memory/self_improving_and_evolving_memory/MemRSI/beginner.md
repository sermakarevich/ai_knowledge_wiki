> [[index|Wiki]] | [[summary|Summary]]

# MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution — Beginner

## What is this about?
This paper is about computer programs that talk with a person over many weeks.
The person shares facts, photos, and updates across many separate talks.
Weeks later, the person asks a question that needs an old fact or photo.
The paper describes a way to keep useful notes from each talk.
The notes are kept in an organized place so a later question can be answered.
The paper also describes a way for the program to get better at note keeping over time.
It does this by checking its own wrong answers.
It then changes how it is trained and keeps only changes that lead to more correct answers.
The work was tested on long talks that include both written messages and images.
The result was more correct answers while keeping fewer notes.
The same trained program also worked on new tasks without extra training.
## Why does it matter?
People expect a personal assistant to remember what they said before.
For example, a person may share a photo of a plant.
Later the person corrects the plant name, and still later says the plant looks different.
A later question may ask about the first photo and the later change together.
If the program keeps the full history of every talk, the history becomes very long.
Programs give less correct answers when they must read very long histories.
Programs also fail to state clearly what is true now.
If the program uses fixed written rules for what to save, the rules do not fit every case.
Some details that seem small now become needed later.
Training only from final correct or wrong answers does not show which note caused the error.
It does not show whether the error came from a missing note, a wrong update, or a note that was not found.
This paper matters because it gives a clear record of what was saved, when, and from what talk.
That record makes it possible to find the cause of a wrong answer.
It then uses that cause to change the training.
## How does it work (in plain steps)?
Step 1: Read one talk and the existing notes.
The program reads the new messages and images from one talk, and the notes saved from earlier talks.
Step 2: Write a small set of notes for that talk.
The program writes what is true now, what happened and on what date, and single facts and what was seen in each image.
Each note keeps a link to the talk and image it came from, and only accepted notes are saved.
Step 3: Repeat for each talk.
After each talk the saved notes are updated, and old notes can be kept, changed, or removed.
The full set of notes after all talks is the stored memory.
Step 4: Answer a question from the notes.
When a question arrives, the program selects useful notes and pulls the linked original messages and images.
A separate answering program reads the selected notes and original messages and then gives an answer.
Step 5: Score the answer.
A separate scoring program compares the answer to the correct answer and gives a number from 0 to 1.
A higher number means a more correct answer.
Step 6: First training to learn valid notes.
The program is first shown correct examples of notes made by a stronger program.
This teaches it the required form, fields, and links.
Then it tries several different notes for the same talk, and each try is scored by how correct the later answers are.
Note forms that lead to more correct answers are kept and strengthened.
Step 7: Check failures and change the training.
The program collects its wrong answers and the full record of notes and links.
It writes a report on what kinds of notes still lead to errors.
It then suggests one change to the training, for example what is scored or how scores change the program.
It trains again for a fixed amount of time with that change.
Step 8: Keep only changes that help.
The new program is tested on talks it did not train on.
If the score is higher, the change and the new program are kept, and if not, the change is dropped.
The kept program then starts the next round of checking and changing.
## Where could this be used?
It could be used in a personal assistant that talks with the same person for months.
The assistant could remember names, dates, plans, corrections, and shared photos.
It could be used in help services where a customer returns many times.
The service could keep what was asked, what was fixed, and what is still open.
It could be used in health or study support where past records and images matter.
The support tool could keep test results, images, and changes over time.
It could be used in work tools that read long message histories.
The tool could keep decisions, dates, and linked files so later questions are answered from notes.
## Key terms
| Term | Plain definition |
| ---- | ---------------- |
| Talk or session | One conversation at one time, with messages and possibly images |
| Note | One short saved statement about a fact, event, or image from a talk |
| Stored memory | The full set of saved notes kept across all talks |
| Note keeping program | The program that reads each talk and writes or updates notes |
| Answering program | The program that reads selected notes and gives an answer to a question |
| Training | Repeated practice where the program changes so future answers are more correct |
| Score | A number from 0 to 1 that states how correct an answer is |
| Source link | Saved information that states which talk and image a note came from |
| History list | Notes ordered by date that state what happened over time |
| Current facts list | Notes that state what is true now after all updates |
| Training setup | The fixed rules for what is scored and how scores change the program |
| Self improvement round | One cycle of finding failures, changing the training, retraining, and keeping the change only if scores rise |
