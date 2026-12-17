> [[index|Wiki]] | [[summary|Summary]]

# Just-in-Time Worlds: An Agentic World Model That Grows Where You Go — Beginner

## What is this about?

- A world model is a computer system that creates a place a person can move through.
- This paper describes a system called JiT-World. JiT-World is a world model.
- The whole place is not made before the person uses it.
- New areas are made shortly before the person reaches them.
- Just-in-time construction means making each area shortly before it is needed.
- The camera is the viewpoint shown to the person. Objects keep a saved record of their position.
- Characters keep moving when the camera cannot see them.
- When the person returns, the saved changes are shown.
- The place does not go back to its earlier state.
- A video model is a program that creates video from instructions.
- The video model creates the moving pictures for JiT-World.

## Why does it matter?

- A useful world must be ready before the person arrives.
- A useful world must keep the effects of actions.
- A useful world must keep changing outside the current view.
- Video models can create detailed pictures and movement.
- Video models keep no clear saved record of the place.
- A video model can remember pictures it has made. It cannot remember a change it never showed.
- An object can move while it is not shown.
- There is then no picture of that move to remember.
- A program that makes plans and writes instructions is called an agent.
- An agent can plan a place and update its saved record.
- An agent cannot easily create every surface during use.
- Leaves, water, cloth, and hands need many details. Fine actions need detailed shapes and movement.
- A mesh is a shape made from many flat surfaces.
- A coarse mesh is a rough mesh with few details.
- Writing a coarse mesh for each object takes time. That time can delay a new area until the person arrives.
- A coarse mesh mixes parts that must be kept exactly.
- It also mixes rough parts that must be corrected.
- The mesh does not mark which parts are in each group.
- JiT-World uses simple boxes instead of coarse meshes.
- A box gives position and size. A box does not give surface detail.
- The video model creates surface detail and detailed movement.

## How does it work (in plain steps)?

1. The person moves through the place.
2. A construction agent plans areas that are not yet made.
3. The agent plans the nearest unmade area first.
4. The agent also plans areas in the direction of travel early.
5. Building happens while the person is in a finished area.
6. Viewing range means the distance the camera can show. Building stays outside that range.
7. An entity is one object or one character in the record.
8. Persistent means kept over time. Each entity keeps the same identity over time.
9. Each entity has a short text description.
10. 3D means length, width, and height. Each entity has a 3D box.
11. A 3D box gives position and size in space.
12. A 3D box does not give shape detail or surface detail.
13. A regional plan is a saved plan for a group of areas.
14. A regional plan gives descriptions, box sizes, and object arrangement.
15. Later areas in the same group reuse that plan.
16. Consistent means areas fit together in a stable way. Reuse helps areas stay consistent.
17. NPC means non-player character. An NPC is a character not controlled by the person.
18. Each NPC has a program that decides its actions.
19. NPC programs can move the NPC. They can handle objects. They can communicate.
20. NPC programs read the saved record of the world.
21. They can read objects outside the camera view.
22. They can therefore act on objects outside the current view.
23. A world engine is the part that runs actions and saves changes.
24. The world engine runs person actions and NPC programs.
25. It updates positions after actions. It saves those updates for later.
26. 2D means width and height on a flat picture.
27. A 2D box is a flat rectangle on the picture.
28. The rectangle shows where an entity should appear.
29. The video model receives the 2D boxes and text descriptions.
30. A block is one short piece of video. The video model makes one block at a time.
31. A frame is one picture in a video. The first frame gives starting appearance.
32. The previous block gives recent appearance and movement.
33. Camera pose means camera position and direction.
34. Two earlier blocks are chosen by closeness of camera pose.
35. Earlier video pieces help the video model keep appearance stable.
36. The video model creates detail inside each box.
37. It creates surfaces and small movements, including hand movement.
38. Training means a program learns from many examples.
39. Training used boxes drawn around objects in real videos.
40. Paired means matched examples in two forms. Training did not need paired 3D models.
41. A token is a small unit of text from a program.
42. Boxes need far fewer tokens than coarse meshes.
43. A chunk is one small area built at one time. Boxes need less time to build a chunk.

## Where can this be used?

- The paper shows free movement through new places.
- Examples include a boardwalk and outdoor paths.
- The paper shows actions with cups and boxes.
- It shows folding a towel. It shows throwing and catching a ball.
- It shows one person handing a cup to another person.
- Games could use large places made during play.
- Places for computer visits could be made during a visit.
- Practice places could show hand actions.
- Stories in which the person acts could use characters that act off screen.
- A character could move an object while the person looks away. The person would see the result on returning the view.
- These uses follow from the features shown in the paper.
- The paper did not test every use listed here.

## Conclusions & takeaways

- The main idea is separation of tasks.
- Agents keep the record of what exists.
- Agents also decide how the world changes.
- The video model creates pictures from boxes and text.
- Boxes state position, size, and movement. Boxes leave detail inside each entity to the video model.
- Saved records let changes persist outside the view.
- Returning to a place shows those saved changes.
- Boxes were faster to write than coarse meshes.
- One chunk took 1.52 seconds with boxes. The same chunk took 14.09 seconds with coarse meshes.
- Boxes used 981 tokens for a place with 96 objects.
- Coarse meshes used 11,214.3 tokens for the same place.
- Tests used 30 places.
- JiT-World scored highest on following object movement.
- Its action completion score was 3.80 out of 4.
- Its picture quality score was 3.53 out of 4.
- The strongest compared method scored 3.33 out of 4 for picture quality.
- The system still has errors in appearance and detailed movement.
- Training used a limited number of examples and limited computing power.
- Better agents could build richer places.
- Better video models could create clearer pictures.
- The same box method could be used with both improvements.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Agent | A program that makes plans and writes instructions from text. |
| NPC | A non-player character controlled by the program, not by the person. |
| Entity | One object or character kept in the saved world record. |
| 3D box | A box record that gives position and size in length, width, and height. |
| 2D box | A flat rectangle on a picture that shows where an entity should appear. |
| Video model | A program that creates moving video pictures from instructions. |
| World engine | The part that runs actions and saves changes to the world record. |
| Camera pose | The position and direction of the camera at one moment. |
| Chunk | One small area of the world built at one time. |
| Block | One short piece of video created at one time. |
| Mesh | A shape made from many small flat surfaces. |
| Token | A small unit of text written by a program. |
