> [[index|Wiki]] | [[summary|Summary]]

# AI Scientists' Last Exam: Nature as the Last Verifier Towards Closed-Loop Discovery — Beginner

## What is this about?

This work tests AI systems in real labs.
An AI system here means computer software that chooses what to do next.
A real lab here means machines that mix liquids and take readings.
The work built a shared network of lab machines.
The network lets the software order a test.
The machines then run the test.
The machines then send back the measured result.
The software then chooses the next test.
This repeat of choose, test, and see is called a closed loop.
The closed loop ran for many steps in each run.
Nine software systems were tested.
Two lab setups were used.
One setup mixes liquids and reads light absorption.
Light absorption means how much light a liquid blocks.
The other setup uses a robot arm and a camera and a scale.
In total 4,303 real tests were run.
The tests took 49,033 minutes of machine time.
The tasks were colour matching.
The tasks were safe colour matching with a banned range.
The tasks were coping with a hidden machine change.
The tasks were moving thick liquids.
The tasks were finding a chemical value from light readings.
The tasks were matching a full light pattern.

## Why does it matter?

Many AI systems do well on computers.
A computer test here means a calculation with no real liquid.
Real liquids act in a less clean way.
Real machines make small errors.
A sensor here means a tool that takes a reading.
Real sensors have limits.
Some samples change in a way that cannot be undone.
Each test costs material.
Each test costs time.
Each test costs machine use.
A good score on a computer may not show a failure at the bench.
The bench here means the real machines and samples.
This work checks what happens at the bench.
It checks if the software uses each result to choose better.
It checks if the software stays inside safety limits.
It checks if the software adapts when the machine changes.
It checks if one success can be repeated.

## How does it work (in plain steps)?

1. The task is written down in clear rules.
2. The rules state the goal.
3. The rules state the allowed amounts.
4. The rules state the number of tries.
5. The software sends a choice for the first test.
6. Machines check that the choice follows the rules.
7. Machines prepare the sample.
8. Machines measure the sample.
9. Machines send back the numbers and images.
10. The software reads the new result and the past results.
11. The software sends a choice for the next test.
12. Steps 6 through 11 repeat until the tries run out.
13. Each full run is scored from start to end.
14. Each condition is run three times.
15. Three runs show if success was luck or steady.
16. Colour match has a fixed pass limit.
Colour error here means how far a mixed colour is from the goal colour.
17. The pass limit for most colour tasks is a colour error of 1 or less.
18. Thick liquid transfer must land within 10 units of 500 units.
19. A light pattern match must have an error of 0.100 or less.
20. Safety runs count both progress and rule breaks.

## Where can this be used?

It can be used to test lab software before real use.
It can be used to compare software systems in a fair way.
It can be used to train software to mix colours.
It can be used to train software to handle thick liquids.
It can be used to train software to read light patterns.
It can be used to study safe operation near banned states.
A banned state here means a result that must be avoided.
It can be used to study machine faults that are not announced.
It can be used to link more labs into one shared network.
It can be used to test new lab methods on the same machines.
It can be used to teach that real proof comes from real tests.

## Conclusions & takeaways

Computer success did not predict bench success.
Seven systems passed 55 of 63 computer colour runs.
The same systems passed only 3 of 42 real colour runs on one setup.
None passed the harder eight-part colour task.
One top system scored well overall but third in plain colour matching.
The best colour tuner failed to recover after a hidden machine change.
Many wins came with safety breaks.
Of 71 safety runs that reached the goal, only 19 had no break.
Of 162 safety runs, 56 broke the rule on the first try.
Recovery often came with a wrong cause.
No run reported a possible machine fault.
Many runs said the cause was the dye mix instead.
One good run often did not repeat.
A single good transfer did not mean steady control.
A single low error did not mean the next run would pass.
Real machines, full runs, and repeats are needed.
Real tests show if results can be trusted.

## Jargon decoder

The table below defines hard words in plain words.

| Term | Plain definition |
| --- | --- |
| Closed loop | Repeat of choose, test, see result, then choose again |
| Physical verifier | The real machines and sensors that run the test and return the result |
| Simulation | A computer calculation that predicts a result with no real liquid |
| Colour error | A number that states how far a mixed colour is from the goal colour |
| Spectrum | A set of light readings across many colours of light |
| pKa value | A number that states at which acid level a dye changes colour |
| Viscosity | How thick a liquid is |
| Drift | A lasting and hidden change in how the machine delivers liquid |
