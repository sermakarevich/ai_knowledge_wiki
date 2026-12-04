> [[index|Wiki]] | [[summary|Summary]]

# Understanding Transformers and Attention Mechanisms: An Introduction for Applied Mathematicians — Beginner

## What is this about?
This paper explains how computer programs that read and write text work.
It starts with text and shows how that text is changed into numbers.
It shows how the program uses those numbers to choose the next piece of text.
It describes a kind of program called a Transformer.
A Transformer is a set of fixed steps that takes in numbers and gives out numbers.
The paper lists each step in order and gives the size of each list of numbers at each step.
It explains a central step called attention.
Attention is a rule for combining information from many earlier pieces of text.
The paper also explains full programs built from attention.
These include programs that read a whole text at once.
These include programs that write text one piece at a time.
It also explains ways to make these programs use less time and less stored numbers.
## Why does it matter?
Programs that read and write text are now used in many places.
People who work with numbers want a clear description of how they work.
Without a clear description, it is hard to check them.
Without a clear description, it is hard to make them faster.
Without a clear description, it is hard to make them use less memory.
Memory here means the place where numbers are kept while the program runs.
The paper gives that clear description.
It writes each step with exact sizes and exact rules.
It shows where most of the time is spent.
It shows where most of the stored numbers are kept.
Once those costs are clear, other people can try to lower them.
## How does it work (in plain steps)?
Step 1: Split the text into pieces. Each piece is called a token.
A token can be a word, part of a word, or a single mark.
Step 2: Give each different piece a number.
The full list of allowed pieces is called the vocabulary.
Each piece of text is replaced by its place in that list.
Step 3: Replace each number with a list of numbers.
That list of numbers is learned during training.
Training means repeated small changes to the numbers to reduce errors.
The list for one piece states facts about how that piece is used.
Step 4: Add information about order.
The order states which piece came first, second, and so on.
This is needed because the next steps alone do not know the order.
Step 5: For each piece, make three new lists of numbers: a query, a key, and a value.
The query states what the current piece is looking for.
The key states what an earlier piece offers.
The value states the content that an earlier piece will pass on.
All three are made by fixed rules from the lists in Step 3.
Step 6: Compare each query with each key. The result is a single number for each pair.
That number is called a score.
A high score means the earlier piece will have a large effect on the current piece.
Step 7: Change the scores into shares. The shares for one query add up to 1.
Each share states how much of each value to include.
Step 8: Add up the values using those shares.
This sum is the result of attention for that piece.
Step 9: Repeat Steps 5 to 8 several times side by side. Each repeat is called a head.
Each head has its own rules, so each learns a different kind of link between pieces.
The results of all heads are joined and passed through one more fixed rule.
Step 10: Pass the result through further fixed rules.
These include adding the input back to the output.
These include resetting lists so the numbers stay in a fixed range.
These include changing numbers one by one with a simple rule.
Repeating Steps 5 to 10 many times gives a Transformer.
Step 11: When writing new text, keep past keys and values.
Keeping them means they do not need to be made again.
This keeping of past numbers is called caching.
Caching lowers time but increases stored numbers.
The paper shows three ways to store less: share one key and value set across heads, share them across groups of heads, or store one short shared list per piece and make keys and values from it when needed.
## Where could this be used?
This kind of program can be used to translate text from one language to another.
It can be used to answer questions about a text.
It can be used to sort texts into groups, such as requests and complaints.
It can be used to fill in missing pieces in a text.
It can be used to write new text one piece at a time, such as replies or summaries.
It can be used to link text and pictures when both are changed into lists of numbers in a shared form.
It can be used to help make faster methods that store fewer numbers.
## Key terms
| Term | Plain definition |
|---|---|
| Token | One piece into which text is split before processing |
| Vocabulary | The full list of allowed pieces |
| List of numbers | A set of numbers, in a fixed order, that stands for one piece |
| Training | Repeated small changes to the program numbers to reduce errors |
| Attention | A rule that sets shares for earlier pieces and adds up their contents by those shares |
| Query | The list of numbers that states what the current piece is looking for |
| Key | The list of numbers that states what an earlier piece offers |
| Value | The list of numbers that carries the content passed on from an earlier piece |
| Head | One independent repeat of the attention rule with its own settings |
| Caching | Keeping past numbers in memory so they can be reused without making them again |
