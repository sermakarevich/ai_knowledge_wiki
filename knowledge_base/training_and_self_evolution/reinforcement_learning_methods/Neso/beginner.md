> [[index|Wiki]] | [[summary|Summary]]

# Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning — Beginner

## What is this about?

- Neso is the name of two computer systems.
- One system is large.
- One system is small.
- Systems change many numbers during training.
- These numbers are called adjustable parts.
- The large one has 27 billion of them.
- The small one has 4 billion of them.
- Some programs read text and write text.
- Such programs are called language models.
- The short name is LLM.
- Neso uses a language model to move a machine arm.
- A machine arm can pick up things.
- Such a machine arm is called a robot arm.
- Neso reads a written instruction.
- It looks at camera pictures.
- It checks the position of the arm.
- It checks if the front part is open.
- The front part opens and closes to hold things.
- This front part is called a gripper.
- Position plus gripper state is called the arm state.
- Neso then sends a short message to the arm.
- This message tells the arm where to go.
- It tells the gripper when to open or close.
- Such a message is called a move command.
- A computer program can copy the real world for practice.
- Such a program is called a simulator.
- Neso practiced only inside a simulator.
- No human showed Neso how to do the tasks.

## Why does it matter?

- A human operator can record an example.
- Such a recorded example is called a demonstration.
- Past systems often needed many demonstrations.
- Recording them costs much time and money.
- Past systems often failed when small things changed.
- A change can be a new object.
- A change can be a new table layout.
- A change can be new words in the instruction.
- Some strong systems cannot be downloaded by others.
- Such systems are called closed.
- Anyone can download and run Neso.
- Such a system is called open.
- Neso learned without human demonstrations.
- It still did pick and place tasks well.
- It also worked on new tasks it never saw.
- It also worked on a real robot.
- This can lower the cost of robot control.

## How does it work (in plain steps)?

- Step 1: Neso reads the instruction.
- Step 2: Neso looks at the pictures and the arm state.
- Step 3: Neso writes down its plan in words.
- Step 4: Neso sends one small move command.
- Step 5: Neso sees the new pictures and the new arm state.
- Step 6: Neso repeats steps 3 to 5 until the task is done.
- Neso learns by trying actions and keeping what works.
- This way of learning is called reinforcement learning.
- Neso gets a score for how well it did.
- Such a score is called a reward.
- Neso gets a reward for full success.
- It also gets a reward for getting closer in clear steps.
- Getting closer in clear steps is called partial progress.
- The clear steps are approach, grasp, lift, and place.
- Partial progress helps when full success is still rare.
- Neso learns easy skills before full tasks.
- Easy skills are grasping one thing or placing one thing.
- This easy-first plan is called a curriculum.
- The full task comes only after the easy skills work.
- Past pictures, words, and results are kept for decisions.
- These kept things are called memory.
- Neso starts with a long memory.
- Later Neso shortens this memory to save computer time.
- Neso also stops a try that makes no progress for 20 turns.
- This avoids wasting time on stuck tries.
- Later Neso removes the partial reward and practices freely.
- The large system made more than 40,000 good tries.
- About 18,000 good tries were kept to teach the small system.
- This teaching from large to small is called distillation.
- Then the small system practiced more on its own.
- The small system can run on small computers.

## Where can this be used?

- It can pick up a bowl and place it on a plate.
- It can stack bowls.
- It can lift a named object off a table.
- It can sort objects into baskets by type.
- It can put a bottle on a rack.
- It can match an orange to a bowl that holds oranges.
- It can work in a simulator with one arm.
- It can work in a new simulator it never saw.
- It can work with two arms although it trained with one arm.
- It can work on a real robot in a lab.
- The small system can run where computers are weak.
- This is useful for homes, shops, and small labs.

## Conclusions & takeaways

- Language models can learn to move a robot arm.
- They can learn from practice alone in a simulator.
- Partial credit makes early learning possible.
- Easy skills first make full tasks easier to learn.
- Stopping stuck tries saves much computer time.
- A large system can teach a small system.
- The small system keeps almost the same skill.
- The skill works on new objects and new places.
- Doing a new task with no extra training is called zero-shot transfer.
- Neso shows zero-shot transfer to new tasks and new places.
- The skill moves from simulator to real robot.
- Much work remains for fast tasks with much touch.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Language model (LLM) | A program that reads text and writes text |
| Robot-use agent | A program that controls a robot from instructions and pictures |
| Simulator | A computer program that copies the real world for practice |
| Reinforcement learning | Learning by trying actions and keeping what works |
| Reward | A score that tells the system how well it did |
| Curriculum | A plan that teaches easy skills before full tasks |
| Memory | Past pictures, words, and results kept for decisions |
| Distillation | Teaching a small system with good tries from a large system |
| Zero-shot transfer | Doing a new task with no extra training |
| Success rate | Share of tries that finish the task fully |
