> [[index|Wiki]] | [[summary|Summary]]

# OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights — Beginner

## What is this about?

This paper describes OpenEmbed, a set of four free search tools.

Each tool takes a request and finds the best matching item from a large collection.

A request can be written words, a picture, or words plus a picture.

An item in the collection can also be written words, a picture, or both.

The four tools differ in size. Size here means the number of adjustable values inside the tool.

The sizes are 0.8 billion, 2 billion, 4 billion, and 9 billion adjustable values.

The larger tools give more correct answers but need more computer memory and time.

All four tools are built on top of an existing public tool called Qwen3.5.

The researchers trained the tools on 109 groups of public examples.

A group is a set of examples collected for one kind of search, for example photos with captions.

One larger tool, the 9 billion version, also used extra examples from 13 web groups.

The tools were tested on 36 picture tasks and 24 document tasks.

Picture tasks include finding a photo from a caption and finding an object inside a photo.

Document tasks include finding the correct page of a report from a question.

The largest OpenEmbed tool scored 81.1 out of 100 on picture tasks and 82.4 on document tasks.

These scores are close to the best company tools that do not share their data or methods.

All OpenEmbed data, computer programs, and trained tools are shared openly.

## Why does it matter?

Before this work, the best search tools of this kind were closed.

Some were only available through a paid company service.

Others shared the trained tool but did not share the training examples or the training programs.

This made it hard for other people to repeat the results or study what works.

The fully open tools that existed gave much less correct answers.

One open 2 billion tool was 15 points behind a leading company tool on the same test.

OpenEmbed closes much of that gap while staying fully open.

That means students, researchers, and small teams can use, check, and improve the tools.

The paper also checks that test questions did not appear in training.

This check matters because a tool will score higher if it has already seen the test.

The researchers removed exact test items and reported how many overlapping items remained.

They also kept two test sets fully separate to check how the tools handle new tasks.

## How does it work (in plain steps)?

1. Collect many kinds of public examples. These include photo captions, object labels, questions about charts, and page questions.

2. Rewrite every example into the same form. Each rewritten example has a request part and a correct answer part.

3. Add a short written instruction to each example. The instruction states the kind of search, for example "find the photo that matches this caption."

4. Turn each request and each answer into a list of numbers. This list of numbers is called an embedding.

5. Place lists with close meaning near each other, and lists with different meaning far apart. Closeness is measured with a standard number comparison.

6. First training round: show the tool many request and answer pairs. Reward the tool when the correct answer is closest. This is done over about 26 million pairs for the 2 billion tool.

7. Adjust the picture part of the tool with small extra values. These extra values change how pictures are read without changing the whole tool. This gave better results than leaving the picture part fixed.

8. Second training round: use two strong ready-made tools as guides. The guides show their own answers on about 10 million pairs. The new tool moves its answers closer to the guides' answers.

9. Add hard wrong answers for document tasks. For example, show other pages from the same document so the tool must pick the exact correct page.

10. Test the tool on separate tests it did not train on. Count how often the top answer is correct. Report scores per task and the average over tasks.

## Where could this be used?

Photo search: a person writes words and the system finds the matching photo.

Caption search: a person provides a photo and the system finds the matching written description.

Document search: a person asks a question and the system finds the correct page of a manual, report, or slide set.

Shopping search: a person provides a photo of an item plus words about a change, and the system finds the changed item.

Question answering over charts: a person asks about numbers in a chart image, and the system finds the written answer or the supporting page.

Photo grouping: a person provides one photo and the system finds photos that show the same place, object, or style.

Research use: other teams can reuse the shared examples and programs to test new ideas without paying for a closed service.

## Key terms

| Term | Plain definition |
| --- | --- |
| Embedding | A list of numbers that stands for one piece of text, one picture, or both, so that close meanings have close numbers. |
| Multimodal | Able to take in or give out more than one kind of input, here written words and pictures. |
| Retrieval | Finding the best matching stored item for a given request. |
| Query | The request given to the tool, which can be words, a picture, or both. |
| Target | The correct stored item that answers a query. |
| Training data | The examples shown to the tool while its adjustable values are being set. |
| Test set | Separate examples used only to check correctness, never shown during training. |
| Contrastive learning | Training that rewards placing the correct answer near the request and wrong answers farther away. |
| Distillation | Training where a new tool is guided by the answers of a strong ready-made tool. |
| Benchmark | A fixed set of tasks and scores used to compare different tools in the same way. |
