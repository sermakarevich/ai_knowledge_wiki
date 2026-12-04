[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retired Engineer Perspective: Quality Over Speed and Auto-Parallel Compiler
**In one sentence:** A retired compiler author argues for choosing quality over speed, backing it with an auto-parallelizing C front-end that shows large GPU speedups, runtime device selection, and ~1000 tests × 9 architectures × 2 variants × 3 optimization levels as his substitute for reviewing every line.
## Key points
- The author is retired, answers only to himself on progress, and describes himself as "a stubborn son of a bitch when it comes to choosing quality over speed."
- His C front-end uses clang to compile to LLVM IR, translates to his IR, then feeds it into the autovectoriser as if it had parsed the code itself, automatically finding data-parallel areas, tracking data-hazards, and writing kernels, boilerplate and data-stream management.
- Preliminary same-source naive-C benchmarks claim speedups from 2.1× (saxpy) to 1,312× (mandel_deep), with checksums required to match to confirm correctness.
- The original saxpy 2.1× claim was corrected: the GPU run took 11,240 µs end-to-end versus 1,398 µs for clang -O2 one thread and 518 µs for xcc all CPU threads, because two 64 MB arrays were copied to/from a GPU-aligned buffer on every run while the GPU pass itself took ~0.8 ms.
- Device choice is made at runtime, not compile time, by measuring a few work-tiles, picking the fastest route, persisting metrics, and opportunistically splitting work (e.g. ~2/3 to a 5080 vs ~1/3 to a 3090); xcd also schedules across LAN / TB4/5 bridge using latency + compute-time characterization.
- The pipeline has 3 stages: (1) greedy acquisition/marking of possibly-vectorizable loops, (2) IR-level validation rejecting pointer-aliasing / object manipulation / data-hazards with fallback to CPU, (3) runtime measurement of fastest execution.
- His testing substitute for personally checking every line is ~1000 "hammers" × 9 architectures × 2 reference/production variants × 3 optimization levels, plus adding at least one test for every slip-through, after 35 years as a software engineer including AuthKit code running on Apple devices.
---
## Retired stance: quality over speed
**Covers:** opening "Yeah, I'm retired" statement

> "Yeah, I'm retired. The only person I have to answer to regarding progress is me. I'm a stubborn son of a bitch when it comes to choosing quality over speed..."

- He adds: "That doesn't mean I don't like progress mind :)".
- Career context given later in thread: "I was a software engineer for the last 35 years or so. Amongst other claims to fame, pretty much all Apple devices on the planet (those actively running Apple OS's, anyway) are running my code, within AuthKit in fact, and one code review was insufficient by policy when making changes."
- On colleague review: "My dear fellow, the statement was that I never used to personally check all my colleagues work. Of course I took part in code review (but then, that's pretty much the same as me reviewing the LLM code, no ?) The statement is that I personally did not review every line of code in the repo."

## C front-end and claimed speedups
**Covers:** compiler description and preliminary results table

Mechanism stated:

> "This morning I got the preliminary results of a 'C' front-end to the compiler (it uses clang to compile to LLVM IR, then translates to our IR, then feeds that IR into the autovectoriser as if it had parsed the code itself)."

Capabilities claimed:

> "it automatically finds places that can be made data-parallel, tracks the data-hazards to make sure its safe to 'GPU' and writes all the kernels, boilerplate and data-stream-management if necessary. Obviously the checksums have to match, so I know it did the work correctly too :)"

| Benchmark | clang -O2 | xcc --par-auto (GPU) | Speed-up |
|---|---|---|---|
| saxpy | 1,546 µs | 726 µs | 2.1× |
| Mandelbrot | 394,238 µs | 2,110 µs | 187× |
| nbody | 37,090 µs | 1,035 µs | 36× |
| perlin | 78,016 µs | 1,850 µs | 42× |
| mandel_deep | 73.2 s | 55.8 ms | 1,312× |

- Described as: "from naive C, with no alterations from the standard 'C' code".
- Author calls them "some pretty fine speedups".
- Follow-up note: "Still working on some of the data-parallel recognition in LLVM IR space. In order to support both C and C++ with the same data-parallel section extraction, I moved the detection from the 'xc source code' phase to the IR lowering phase" and "The above results are all single-loop extractions and the double-loop ones are still ongoing."

## Saxpy correction: auto picked CPU, not GPU
**Covers:** keldaris nitpick and spacedcowboy correction table

Challenge quoted verbatim:

> "A saxpy kernel is both trivial to write optimally and trivially memory bound virtually everywhere, so between a 3090 and a dual channel DDR5-6000 system there should pretty much always be a ~10x difference. Any idea what's going on there?"

Author response:

> "Darn. Good catch. Have an upvote :)"

What he thought vs what happened:

- Thought data was from M4 Max MBP and that C front-end annotated heap buffers with `simd:` unified-memory annotation, e.g. `simd:u8* ptr = new u8[4096]`, avoiding buffer-copying.
- Found: "The CFE is not marking buffers that get allocated on the heap with the simd: annotation (this is a bug, I will fix it), so you are absolutely correct and the numbers as presented above don't stand up for saxpy."

Corrected table:

| saxpy, M4 Max (C, --par-auto) | Time |
|---|---|
| clang -O2, one thread | 1,398 µs |
| xcc, all CPU threads | 518 µs |
| xcc, auto (picks all CPU threads) | 593 µs |
| xcc, GPU | 11,240 µs |

Explanation:

> "Each saxpy pass takes about 0.8ms on the GPU itself, but just over 11ms end to end. Almost all of the difference is copying the two 64 MB arrays to and from the GPU-aligned buffer on every run. The 2.1× over clang is just memory bandwidth: one core can't saturate the M4 Max's memory bus and 16 can."

On 'auto' mode:

> "The 'auto' mode (the default unless you pin a kernel as must-use-this-execution-style) measures a few iterations of the work-tiles at runtime, and picks the fastest to run the full job with on the local hardware at runtime (unless it has metrics from a previous run)."

> "Bottom line: what is actually happening here is that the 'auto' mode (also in the original table header) is doing its measurement, and picking the fastest route - which is the 'all CPU threads' mode."

Apology quoted:

> "What was misleading was the '(GPU)' in the original table header, I have to apologise for that."

Follow-up on Metal/unified memory:

- keldaris: for M4 Max expected 1.5-2x and recalled Metal needed special flag plus alignment to avoid staging; warned to include staging-buffer overhead, not just nominal bandwidth, in cost model.
- spacedcowboy: "Yep, Metal has a 'noCopy' initialisation, otherwise it'll do a copy to aligned data first." Costs are "latency-time-based (time to prepare the system for execution) coupled with execution-time-based" and "done by measurement, not prediction" at runtime; network latency timings updated via periodic heartbeat, with error handling for node drop-off.

## Runtime scheduling, backends, and network
**Covers:** multi-GPU / LAN / Thunderbolt scheduling claims

- Manages local network: "you can run xcd on machines on your lan, or via the TB4/5 bridge between Macs and it'll schedule on other GPUs, just like it manages multiple GPUs on the local machine. It characterises both latency and compute-time to figure out which devices are worth scheduling on."
- Backends handled: "It handles MSL on Apple devices, PTX on Nvidia cards, Spir-v on Windows, Linux, and Android, and WGSL in the browser."
- Splitting example: "It'll quite happily divide up the parallel task across a 3090 and a 5080 on my Windows test box for example, with the 5080 doing ~2/3 of the work, because the scheduler is opportunistic." Elsewhere: "The divide between the 5080 and the 3090 in my Windows test box is about 2:1."
- Thunderbolt example: M4 Max to wife's M3 Max measured "37 Gbit/sec connection"; with 10 GBit NIC "it will work pretty well too", with "only" 1 Gbit "it'll be faster to do it locally" unless work-units are very compute-intensive — "and xcd will work that out at runtime".
- Scheduler described as opportunistic: faster cards naturally get more work "because the scheduler just keeps all cards busy", with tiled work-units overlapping compute/data-transport.

## Three phases, tiling, and dependencies
**Covers:** acquisition / validation / runtime-measurement explanation and Mandelbrot example

Three phases quoted:

- "Acquisition: Greedy annotation of any possible data-parallel opportunities."
- "Validation: Always done at the IR level, here we can check that there are no data-hazards, that a variable isn't being read from and written to in the same loop for example, or any aliased pointers, etc. etc. Anything that doesn't meet the cut has its annotation stripped, and we fall back to CPU, though it may still be vectorised on the CPU."
- "Runtime measurement of which method is fastest, on the hardware that's actually running the code, with persistence to the local machines settings (defaults on a Mac, registry on Windows,...)."

Also summarized as: "1) by being greedy about which loops could possibly vectorise and marking them, 2) by analysing the IR to reject loops which do pointer-aliasing, or object manipulation, or... and then 3) by measuring the fastest way these known-safe kernels could execute."

Dependency rules:

- "Within a block, iterations must be independent. A loop where each iteration reads the one before (b[i] = b[i-1] + 3) stays an ordinary loop."
- "Reductions are the one cross-tile dependency it handles. Each tile, on whatever device, produces a partial sum, min or max, and the runtime combines them."
- "The scheduler sees the topology, not the workers. It splits a block into tiles and hands them out by each device's measured speed, local or remote. Each worker sees only its tiles plus the slices of input those tiles read."
- "For streaming, two blocks in sequence works. Each block finishes on every device before the next statement runs, so the second can safely read the first's output."
- Memory caching: discrete GPU (Vulkan/Cuda) keeps resident arrays not written since last upload; remote xcd keeps slices/kernels so repeat runs send hashes not data; "Metal and integrated Vulkan: simd: memory isn't copied at all."
- Scope limit: "One thing I'm not trying to do is cover all possible cases automatically - that way lies unbounded complexity, and I'm a fan of simple code working well with low cognitive load."
- Full Mandelbrot `par mandel :reduce(+ total)` xc example with W 2048 given in chunk as complete GPU-runnable program.

## Licensing, HN visibility, and testing as verification
**Covers:** open-source terms, submission complaints, and test-farm gate

Licensing:

> "Bottom line: GPL3 for the compiler, standard library exclusions for derived works, so use it for anything but feed me back improvements to the compiler itself, and you don't get to redistribute it as your own."

HN visibility complaints:

> "Hacker News isn't interested - any post I make linking to the webpages is immediately blocked/dead so I'll wait until the C++ front-end is ready (some time next week) and announce it somewhere else."

> "I've submitted it twice (though the 'C' front end is new) and it bombed both times - the second time within seconds of submission."

> "I think it's my own fault, I've posted the link to the compiler pages several times in what I thought were relevant posts, and I think HN thinks I'm spamming."

Testing as verification:

> "Except it's about 1000 'hammers' (aka tests), x 9 different architectures, x 2 different (a reference and a production) variants, and x 3 different optimisation levels. Every time I find something that slipped through, it gets at least one test written to cover it in the future. My main time-sink is the hours it takes to run the 'gate' before a release across the test-farm."

On authorship of tests:

> "Me. That would be me. Based on a solid 6 months or so of testing, probing for weaknesses, and building a test to keep the system on the straight and narrow after finding a problem."

> "do I think the compiler is perfect ? No. No I don't. Is it as good as I can make it ? Why yes, yes it is."

Related thread notes present in chunk: jimbokun says "compilers are a good candidate for verification through thorough testing. If a comprehensive test suite passes, reviewing every line of code isn't so important."; mrheosuper questions "who decides what hammer to use"; rurban notes Anthropic's C compiler "had no testsuite at all. I ran it through my testsuites and it failed miserably."
