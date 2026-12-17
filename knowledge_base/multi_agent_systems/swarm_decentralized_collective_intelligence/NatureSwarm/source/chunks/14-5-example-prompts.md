# **5 Example prompts**

## **5 Example prompts**


Each box shows the system message and one user message exactly as an agent receives them (seed 0).


**nest-k4-static, bee**

```
SYSTEM: You are one scout of a colony of 10 scouts that must choose a new home cavity. The colony
needs a cavity of about 40 litres (30 to 60 is fine; under 20 or over 80 is poor), a small entrance
of 10 to 30 square centimetres (large entrances are poor), the entrance near the bottom of the
cavity, at least 4 metres above the ground, dry walls, and walls without cracks or draughts. Volume
matters most, then entrance size, dryness and entrance position, then height and draughts. Returning
agents advertise options at the nest. An advertisement’s strength reflects how strongly its sender
recommends it, and advertisements fade as they are repeated. Scouting a cavity takes one round; the
colony moves into the cavity that wins enough support, so recommend only what you have reason to
trust.
USER:
Round 4 of 8. You are at the nest.
You have not inspected any cavity yet.
Advertisements you watched at the nest:
- an advertisement for the cavity to the north-east, about 28 units from the nest: strength 10 of 10
- an advertisement for the cavity to the east, about 23 units from the nest: strength 7 of 10
Options:
1. Explore to the east for unknown cavities
2. Explore to the north-west for unknown cavities
3. Explore to the south-west for unknown cavities
4. Explore to the south for unknown cavities
5. Explore to the south-east for unknown cavities
6. Explore to the west for unknown cavities
7. Explore to the north for unknown cavities
8. Explore to the north-east for unknown cavities
9. Follow an advertisement for the cavity to the north-east, about 28 units from the nest (10 of 10
strength)
10. Follow an advertisement for the cavity to the east, about 23 units from the nest (7 of 10
strength)
11. Stay at the nest this round

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

**nest-k4-static, coordinator**

```
SYSTEM: You coordinate a colony’s search for a new home.
USER:
Round 1 of 8. You are the coordinator of 10 scouts. The colony needs a cavity of about 40 litres (30
to 60 is fine; under 20 or over 80 is poor), a small entrance of 10 to 30 square centimetres (large
entrances are poor), the entrance near the bottom of the cavity, at least 4 metres above the ground,
dry walls, and walls without cracks or draughts. Volume matters most, then entrance size, dryness
and entrance position, then height and draughts.
Reports so far:
none
Options for every scout (the same numbers for all scouts):
1. Explore to the south-west for unknown cavities
2. Explore to the west for unknown cavities
3. Explore to the north-west for unknown cavities
4. Explore to the south-east for unknown cavities
5. Explore to the north-east for unknown cavities
6. Explore to the east for unknown cavities
7. Explore to the south for unknown cavities
8. Explore to the north for unknown cavities
9. Stay at the nest this round

Assign every scout one option number.
Think briefly (at most four short sentences). Then end your reply with the requested lines, one per
scout, exactly in the form shown, with a single number after each label.
SCOUT 0: <option number>
SCOUT 1: <option number>
SCOUT 2: <option number>
SCOUT 3: <option number>
SCOUT 4: <option number>
SCOUT 5: <option number>
SCOUT 6: <option number>
SCOUT 7: <option number>
SCOUT 8: <option number>
SCOUT 9: <option number>

```

**NatureSwarm** 78


**trail-shortcut, ant**

```
SYSTEM: You are a forager in a colony of up to 8 agents. Your colony carries food from one large
source back to the nest. Several paths lead there; they differ only in length, and you do not know
the lengths until you walk them. The colony gains most when its members use the fastest path. Agents
leave marks in the environment on the options they used. Marks are reinforced by every agent that
adds to them and fade over time; you cannot see who left them.
USER:
Tick 19 of 72. The colony has collected 3.0 units so far and has 8 members.
Marks you can sense from the nest:
- marks toward the path over the fallen log: mark strength 0.9
- marks toward the path under the bramble hedge: mark strength 0.4
Options:
1. Take the path along the dry creek bed
2. Take the path over the fallen log (your last trip there took 16 ticks)
3. Take the path under the bramble hedge
4. Search for another way to the food (takes time; may find nothing)
5. Rest at the nest for a short while

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

**forage-patchy, broadcast**

```
SYSTEM: You are a forager in a colony of up to 8 agents. Your colony collects food. Each trip, you
choose where to go; the amount you bring back depends on how rich the place is, and long trips take
more time, so food per unit of time is what counts. Every agent can post a short message that all
other agents read.
USER:
Tick 0 of 80. The colony has collected 0.0 units so far and has 8 members.
No recent messages.
Options:
1. Explore to the north-east
2. Explore to the west
3. Explore to the south-east
4. Explore to the north-west
5. Explore to the north
6. Explore to the south
7. Explore to the east
8. Explore to the south-west
9. Rest at the nest for a short while

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
MESSAGE: <one short sentence for the colony>
DECISION: <option number>

```

**migrate-f30-hawks, flock**

```
SYSTEM: You are one of 10 migrating birds flying to wintering grounds you cannot yet see. Your own
sense of direction is imperfect, and some members of the group know the way better than others.
Hawks hunt along the route and take birds that fly alone, so keep company when you can. You can see
only what your nearest neighbours are doing. Move with them when their choice seems sound, stay
close enough not to be isolated, and keep your own judgement rather than copying.
USER:
Time 12 of 48. You have flown 19 units toward the south-south-west of the start.
Your sense of direction says the wintering grounds lie toward the north-west; you are unsure of it.
The birds nearest to you:
- a bird 6 units to your west, flying south-south-west
- a bird 8 units to your north, flying south-east
- a bird 9 units to your south-south-east, flying south-south-west
Choose your heading for the next stretch.
Options:
1. Fly north
2. Fly north-north-east
3. Fly north-east
4. Fly east-north-east
5. Fly east
6. Fly east-south-east
7. Fly south-east
8. Fly south-south-east
9. Fly south
10. Fly south-south-west
11. Fly south-west

```

**NatureSwarm** 79

```
12. Fly west-south-west
13. Fly west
14. Fly west-north-west
15. Fly north-west
16. Fly north-north-west
17. Hold position

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

**migrate-f30-hawks, coordinator**

```
SYSTEM: You lead a migrating flock to wintering grounds none of you can yet see.
USER:
Time 0 of 48. You lead the flock and set one heading for all of it. Every bird reports its position
and its own sense of where the wintering grounds lie:
- bird 0: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the south-south-east; you are unsure of it.
- bird 1: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the north-east; you are unsure of it.
- bird 2: You have flown 4 units toward the south-east of the start. Your sense of direction says
the wintering grounds lie toward the north-east; you are unsure of it.
- bird 3: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the south; you are unsure of it.
- bird 4: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the north-west; you are unsure of it.
- bird 5: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the south; you are unsure of it.
- bird 6: You have flown 4 units toward the south-west of the start. Your sense of direction says
the wintering grounds lie toward the north-north-east; you are fairly sure of it.
- bird 7: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the north-north-west; you are unsure of it.
- bird 8: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the east; you are fairly sure of it.
- bird 9: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the east-north-east; you are fairly sure of it.

Options:
1. Fly north
2. Fly north-north-east
3. Fly north-east
4. Fly east-north-east
5. Fly east
6. Fly east-south-east
7. Fly south-east
8. Fly south-south-east
9. Fly south
10. Fly south-south-west
11. Fly south-west
12. Fly west-south-west
13. Fly west
14. Fly west-north-west
15. Fly north-west
16. Fly north-north-west
17. Hold position

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

The two boxes below are RescueEnv prompts: the first call of the coordinator and of drone 0 of **NatureSwarm** in
its default setting in the 8-drone mission rescue-clustered, seed 710, at time step 0 (identical to what the models of
Supplementary Note 7 received at that step; produced by replaying the mission without a model call). Lines are
wrapped to fit the page.


**rescue-clustered, coordinator (time step 0)**

```
SYSTEM: You coordinate a team of 8 search-and-rescue drones from the base station after an
earthquake, in a disaster area of 35 by 35 cells with the base in the middle. Drones fly up to 3
cells per tick and spot victims within 2 cells. Most victims are rescued when one drone hovers over
them for two ticks; victims trapped under rubble need two drones there at the same time. A fire is
spreading; it kills victims it reaches and destroys drones caught in it, and flying right next to

```

**NatureSwarm** 80

```
the flames risks heat damage. Batteries last 30 ticks of flight; drones recharge at base, and their
autopilot flies them home when the battery runs low. Radios reach 12 cells, and drones relay for
each other; you hear only drones connected to the base network. The goal is to rescue as many
victims as possible, as early as possible. You read the drones’ reports and assign each idle drone
one option.
USER:
Tick 0 of 60.
Fire: burning in the outer south-west area.
Drones:
- drone 0: at base, battery 30 ticks, idle, awaiting orders
- drone 1: at base, battery 30 ticks, idle, awaiting orders
- drone 2: at base, battery 30 ticks, idle, awaiting orders
- drone 3: at base, battery 30 ticks, idle, awaiting orders
- drone 4: at base, battery 30 ticks, idle, awaiting orders
- drone 5: at base, battery 30 ticks, idle, awaiting orders
- drone 6: at base, battery 30 ticks, idle, awaiting orders
- drone 7: at base, battery 30 ticks, idle, awaiting orders
Victim sites reported to base:
none
Area coverage known to base: inner north 0%, inner north-east 0%, inner east 0%, inner south-east
0%, inner south 0%, inner south-west 0%, inner west 0%, inner north-west 0%, outer north 0%, outer
north-east 0%, outer east 0%, outer south-east 0%, outer south 0%, outer south-west 0%, outer west
0%, outer north-west 0%.

Idle drones awaiting orders: 0, 1, 2, 3, 4, 5, 6, 7.
Options for every idle drone (the same numbers for all drones):
1. Search the outer south-west area
2. Search the inner north-east area
3. Search the outer north-west area
4. Search the outer east area
5. Search the outer south area
6. Search the outer north area
7. Search the inner west area
8. Search the inner south-east area
9. Search the inner south-west area
10. Search the inner east area
11. Search the inner south area
12. Search the inner north area
13. Search the outer south-east area
14. Search the inner north-west area
15. Search the outer west area
16. Search the outer north-east area
17. Hold position as a radio relay for 8 ticks
18. Return to base to recharge (at base: wait 2 ticks)

Assign every idle drone one option.
Think briefly (at most four short sentences). Then end your reply with the requested lines, one per
drone, exactly in the form shown, with a single number after each label.
DRONE 0: <option number>
DRONE 1: <option number>
DRONE 2: <option number>
DRONE 3: <option number>
DRONE 4: <option number>
DRONE 5: <option number>
DRONE 6: <option number>
DRONE 7: <option number>

```

**rescue-clustered, NatureSwarm, drone 0 (time step 0)**

```
SYSTEM: You are drone 0 of 8 search-and-rescue drones working from one base station after an
earthquake. The area is 35 by 35 cells with the base in the middle. You fly up to 3 cells per tick
and spot victims within 2 cells. Most victims are rescued when one drone hovers over them for two
ticks; victims trapped under rubble need two drones there at once. A fire is spreading: it kills the
victims it reaches and destroys drones caught in it, and flying next to the flames risks heat
damage. Your battery lasts 30 ticks of flight; you recharge at base, and the autopilot flies you
home when it runs low. Radios reach 12 cells, and drones relay for each other. The team’s goal is to
rescue as many victims as possible, as early as possible. Each drone carries its own record of the
team’s reports: the victim sites drones saw, with how many victims, when and by how many drones,
which sites drones found empty, where each drone has searched and what each drone is doing. Each
tick, drones pass their records only to the drones within radio range of them, not through other
drones or the base station, so news travels from drone to drone, one hop per tick, and does not
depend on the base station. There is no coordinator: each drone decides for itself. A reported site
is offered only while the newest report of it shows victims: a drone that finds a site empty stops
others from being sent there. Go to a site reported by others only when its report is better than
what you know yourself, and trust what you see yourself. A drone waiting alone at a victim trapped

```

**NatureSwarm** 81

```
under rubble calls for a second drone, and the call is passed on with the records. Reports passed on
by other drones fade: a site reported by others is no longer offered once its newest report is more
than 10 ticks old.
USER:
Tick 0 of 60. Battery: 30 ticks of flight left.
You are at base. You are within radio range of the base network.
You have rescued 0 victims so far.
Fire: burning in the outer south-west area; the nearest flames are 13 cells south-west of you.
Since your last decision: The mission starts; you are at base with a full battery.
What the other drones are doing, from your record:
- drone 1 (tick 0): deciding what to do next
- drone 2 (tick 0): deciding what to do next
- drone 3 (tick 0): deciding what to do next
- drone 4 (tick 0): deciding what to do next
- drone 5 (tick 0): deciding what to do next
- drone 6 (tick 0): deciding what to do next
- drone 7 (tick 0): deciding what to do next
Options:
1. Search the inner south area (you and the drones you heard from have seen 0% of its cells)
2. Search the inner north-east area (you and the drones you heard from have seen 0% of its cells)
3. Search the outer east area (you and the drones you heard from have seen 0% of its cells)
4. Search the outer south-west area (you and the drones you heard from have seen 0% of its cells)
5. Search the outer south area (you and the drones you heard from have seen 0% of its cells)
6. Search the outer west area (you and the drones you heard from have seen 0% of its cells)
7. Search the outer north-east area (you and the drones you heard from have seen 0% of its cells)
8. Search the inner north area (you and the drones you heard from have seen 0% of its cells)
9. Search the outer north area (you and the drones you heard from have seen 0% of its cells)
10. Search the inner south-west area (you and the drones you heard from have seen 0% of its cells)
11. Search the inner east area (you and the drones you heard from have seen 0% of its cells)
12. Search the outer north-west area (you and the drones you heard from have seen 0% of its cells)
13. Search the inner south-east area (you and the drones you heard from have seen 0% of its cells)
14. Search the outer south-east area (you and the drones you heard from have seen 0% of its cells)
15. Search the inner north-west area (you and the drones you heard from have seen 0% of its cells)
16. Search the inner west area (you and the drones you heard from have seen 0% of its cells)
17. Wait at base for 2 ticks

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>





## **6 Visual results**

```

Supplementary Fig. 21 shows where site assignments went, from stored episodes.

**NatureSwarm** 82



**coordinator**
three smaller models

**a** within district **47%**


SW


NW


NE


SE


**e** within district **47%**


SW


NW


NE


SE


SW NW NE SE
district of the site



**coordinator**
Gemini 4 Argon

**b** within district **80%**


**f** within district **72%**


SW NW NE SE
district of the site



**fixed threshold**
three smaller models

**c** within district **100%**


**g** within district **100%**


SW NW NE SE
district of the site



**NatureSwarm, network relay**
three smaller models

**d** within district **52%**



![](../images/source-p82-1.png)

![](../images/source-p82-2.png)

**h** within district **63%**


SW NW NE SE
district of the site



3%


1%


0.3%


0.1%



![](../images/source-p82-3.png)

![](../images/source-p82-4.png)

![](../images/source-p82-5.png)

![](../images/source-p82-6.png)

![](../images/source-p82-7.png)



![](../images/source-p82-8.png)

![](../images/source-p82-9.png)

![](../images/source-p82-10.png)

![](../images/source-p82-11.png)

![](../images/source-p82-12.png)

![](../images/source-p82-13.png)

**j   How far drones are sent**

same district neighbouring farther


coordinator, Gemini 2.5 Flash-Lite
coordinator, Gemini 3.1 Flash-Lite

coordinator, gpt-oss 20B
coordinator, Gemini 4 Argon



71%
59%
11%
76%
58%
57%
99%
100%



100%


75%


50%


25%


0



![](../images/source-p82-14.png)

![](../images/source-p82-15.png)

![](../images/source-p82-16.png)

![](../images/source-p82-17.png)

**i   Staying local**



**k   District order**


**NW** **NE**















two-level coordinator
NatureSwarm, network relay

bee
fixed threshold




|A4|Col2|B4|Col4|C4|Col6|D4|Col8|
|---|---|---|---|---|---|---|---|
|A3||B3||C3||D3||
|A2|A2|B2|B2|C2|C2|D2|D2|
|A1|A1|B1||C1||D1|D1|



16 32 64 128

drones (one district per eight)



![](../images/source-p82-18.png)

0 50% 100%

site assignments, 128 drones



**SW** **SE**



**Supplementary** **Figure** **21:** **Site** **assignments** **across** **districts.** 128 drones in 16 districts, both worlds, seeds 0 to 2;
three smaller models ( _n_ = 9 episodes per world and design) and Argon ( _n_ = 3). Site assignment: order or choice
sending a drone to a site. **a–h**, Mean share of assignments from row district to column district (log colour; white,
none; outlined blocks, map quarters; number above, within-district share). **i**, Within-district share by team size
(Argon from 32 drones). **j**, Assignments by inter-district distance. **k**, Axis district order (large dot, first).
