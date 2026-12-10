> [[index|Wiki]] | [[summary|Summary]]

# Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck — Beginner

## What is this about?

This study asks a simple question: can a computer program that writes text change a finished program file by changing the file itself?

Normally, people change the readable building files and then use a building tool to make a new finished file. Here, that building tool is not used.

The text-writing system gets the finished file shown as ones and zeros. It also gets a short request, such as change a number from 10 to 20. It must give the changed parts as a replacement. The finished file itself is then run to check if the change works.

The study tested six different text-writing systems. Each system tried 100 small tasks. Each task was tried in 10 slightly different forms, so there were 6,000 tries in total.

One system solved almost all tries using only ones and zeros. It solved 491 of 500 tries.

One system needed an extra helper list to solve almost all tries. It solved 238 of 500 tries with ones and zeros alone, and 490 of 500 tries with the helper list.

The other four systems failed most tries, even with the helper list. With the helper list they solved between 90 and 190 of 500 tries.

The tasks fell into three groups.

One group changed a stored number or text, such as a limit of 56 changed to 84.

One group changed a choice, such as using the smaller number instead of the larger number.

One group added new behavior, such as a new check for zero before division.

The study found two hard steps.

The first hard step is reading ones and zeros and finding what each part does.

The second hard step is writing a replacement that fits and works.

## Why does it matter?

Sometimes the readable building files are lost. Sometimes the finished file comes from someone else and the building files are not shared. Sometimes the old building process can no longer be repeated. In those cases, the finished file itself must be fixed.

This matters for repairs and for safety fixes.

If a text-writing system can change the finished file directly, repairs can be faster.

People would not need to rebuild the whole file from readable files.

The study also shows what is still hard.

Finding the right place in ones and zeros is hard for most systems.

With only ones and zeros, most failures picked the wrong place.

With the helper list, most failures picked the right place but wrote the wrong new bytes.

Writing a replacement with the exact correct ones and zeros is also hard.

Even one wrong digit in a long replacement can make the change fail.

Knowing this helps people decide when to trust such a system and when to give it more help.

## How does it work (in plain steps)?

The study follows the same steps for every try.

Step 1: Pick one small finished program file. The file is about 1,500 bytes in size. It is shown as ones and zeros, eight digits for each byte, in file order.

Step 2: Give a short change request. The request is one or two sentences. It says what should be different, such as use a larger number or change a choice.

Step 3: The system answers once. It has no extra tools and gets no feedback. Its answer must list replacements. Each replacement names a run of bytes from the file and what to put in its place. The replacement must have the same length, so the file length does not change.

Step 4: Check the answer. First, check that the answer arrived in time and holds a replacement. Then check that each named run occurs exactly once in the file. Then check that no two replacements overlap. If any check fails at this point, the try fails before the file is run.

Step 5: Run the changed file.

The changed file is run with 5 to 8 hidden checks.

Some checks test the new behavior.

Some checks test that old behavior still works.

The try counts as solved only if all checks pass.

A try can fail by changing the wrong place, by writing wrong new bytes, or by breaking old behavior.

Step 6: Repeat with different help.

Some tries give no readable building files.

Some tries give headers, older files, the full building file, or the exact change.

Half the tries also give a helper list.

The helper list shows the same bytes already translated into named steps, with addresses and file parts.

Comparing tries with and without this list shows how much of the difficulty is in reading ones and zeros.

## Where could this be used?

This kind of direct change could be used where the finished file must be fixed and the building files are missing.

It could be used to repair old programs that are still in use.

It could be used to add a safety check, such as stopping division by zero.

It could be used to change a stored number, text, or limit.

It could be used to change a choice between two actions.

In all these uses, the study says one helper should come first.

A separate tool should translate the bytes into named steps before the text-writing system is called.

The replacement should also be checked by a tool for byte order and by running hidden checks.

This matters because some systems copied bytes in the wrong order from the helper list.

The study only tested very small files.

Larger files would need a tool to select which part to show, because the whole file would be too long.

## Key terms

| Term | What it means |
|---|---|
| Language model | A system that reads text and writes text in reply |
| Executable | A finished program file that the computer can run |
| Source code | Readable building files that people write |
| Compiler | The building tool that turns readable files into a finished file |
| Bits | Ones and zeros that stand for the contents of a file |
| Byte | A group of eight ones and zeros, one small unit of a file |
| Instruction | One step the computer follows, stored as bytes in the file |
| Data | Stored numbers and texts in the file that are not steps |
| Disassembler listing | A helper list that shows the same bytes already translated into named steps |
| Change request | The short written request that says what should be different |
| Hidden tests | Checks kept from the system that run the changed file and judge if it works |
| Edit | A named replacement of bytes with new bytes of the same length |
