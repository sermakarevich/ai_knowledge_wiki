> [[index|Wiki]] | [[summary|Summary]]

# Towards Training Your Language Flow Model from Scratch — Beginner

## What is this about?

This paper is about a new way to build a text writing program.
A model is a computer program that writes text.
The program studied here starts with random numbers.
It changes the random numbers step by step.
The end result is an answer in words.
The paper trains a program of this type with 8 billion settings.
The name of the program is FLUNG 8B.
The training uses about 1 trillion word pieces from public texts.
A token is a small piece of a word.
The training uses only public data.
It does not copy another ready made program.
It uses only a ready made list of word pieces.
That list is called a tokenizer.
A tokenizer is a tool that cuts text into tokens.
The paper shows this type of program can answer questions.
It can follow instructions.
It can solve math problems.
It can write computer code.

## Why does it matter?

Most text programs write one token after one token.
They cannot change a token after they write it.
The new program can change every token until the last step.
This can reduce mistakes that cannot be changed later.
It can also write many tokens at the same time.
That can make writing faster.
Past work of this type only wrote short plain texts.
It was not clear if it could do full tasks.
This paper tests full tasks.
Those tasks are questions and instructions and math and code.
The result matters for faster text programs.

## How does it work (in plain steps)?

1. Cut public text into tokens with the tokenizer.
2. An embedding is a list of numbers that stands for a token.
3. Give each token a short list of numbers.
4. Keep all lists at the same small length.
5. Add random numbers to the lists.
6. A noise level is a number that says how much randomness was added.
7. Show the mixed numbers and the noise level to the program.
8. Ask the program to guess the first tokens.
9. A prediction is a guess about the correct token.
10. Compare the guess with the true token.
11. Change the settings to make the next guess better.
12. Repeat this many times with many texts.
13. Spend more training time on hard noise levels.
14. A hard noise level is one where the guess is still unclear.
15. Start with random numbers when writing new text.
16. Guess all tokens at once.
17. Use the guesses to make the numbers less random.
18. Repeat until the numbers show clear tokens.
19. Write out the final tokens as text.
20. Do extra training to write in fewer steps.
21. Do extra training with good and bad answers.
22. Do extra training with points for correct answers.

## Where can this be used?

It can be used to answer school questions.
It can be used to follow clear user instructions.
It can be used to solve grade school math.
It can be used to solve harder math problems.
It can be used to write simple computer programs.
It can be used to check computer programs with tests.
It can be used for chat that says it does not know.
It can be used to refuse false claims about fake people.
It can be used to correct questions with a false claim.

## Conclusions & takeaways

The new training method works starting with no copied program.
Small number lists work better than large number lists.
Focused training time works better than even training time.
The 8B program matches similar public programs on math.
The 8B program matches similar public programs on code.
The 8B program matches similar public programs on instructions.
It stays good when it writes many tokens at once.
Extra training with points improves all scores.
Extra training improves honest answers the most.
It still scores lower than the strongest older programs.
Those older programs use much more training data.
Flow programs are now a working choice for text.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Token | A small piece of a word used by the program |
| Embedding | A list of numbers that stands for one token |
| Noise level | A number that says how much randomness is present |
| Training | Repeated change of settings to improve guesses |
| Distillation | Extra training to need fewer steps when writing |
| Preference training | Extra training with good and bad answers |
| Reward training | Extra training with points for correct answers |
| Parallel decoding | Writing many tokens at the same time |
