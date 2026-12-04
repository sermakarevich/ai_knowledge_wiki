> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck — X post

## Post

Interesting read on editing executables from Camilo Chacon Sartori, Apeiron researcher, saying LLMs can patch bytes with no compiler.
DeepSeek 238/500 to 490/500 with objdump listing, $0.11 to $0.012 a fix.
Run the disassembler first.
Would you ship it?
https://arxiv.org/pdf/2611.35246

## Long version

Interesting read on editing executables from Camilo Chacon Sartori, Apeiron researcher, saying LLMs can patch bytes with no compiler.

100 tiny 1.5KB programs as bits, one search-replace edit, hidden tests. Same prompt plus objdump listing, the bytes as assembly text, wins big.

DeepSeek-V4.1-Flash 238/500 to 490/500 with the listing, $0.11 to $0.012 per solved run; Claude Opus 5.5 491/500 to 498/500. Other four stay below 38% even with help - writing the edit is the second wall.

My take: never feed raw bits, run the disassembler first. Narrow test, 1.5KB padded binaries only, so watch, not deploy.

Would you ship a byte patch with no compiler in the loop?
https://arxiv.org/pdf/2611.35246

## Reply

Camilo Chacon Sartori, Apeiron Intelligence, Nov 2026 - single-author paper, 100 tiny AArch64 tasks, 6,000 runs.

## Media

none

## Why this angle

Core idea: LLMs can edit executable bytes directly, and a disassembler listing removes the decoding bottleneck; carried by "Run the disassembler first."
Chose the DeepSeek 238/500 to 490/500 plus $0.11 to $0.012 cost drop because it is the biggest paired listing gain and it proves the take in money and tokens; kept the Claude near-ceiling and the other four below 38% so the take is not oversold, with the 1.5KB padded-binary caveat setting the watch verdict.
