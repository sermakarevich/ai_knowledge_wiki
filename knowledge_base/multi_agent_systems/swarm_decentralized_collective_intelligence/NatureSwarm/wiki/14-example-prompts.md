> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Example prompts
**In one sentence:** Section 5 shows the exact system and user messages agents and coordinators receive — seed 0 for the small environments and a replayed seed 710, time step 0 for RescueEnv — with the task rules, local observations, numbered options, and a strict final-answer format.

## Key points
- Every example follows the same reply contract: brief thinking of at most four short sentences, then labelled lines with a single option number after each label, such as `DECISION: <option number>`.
- The nest bee example (round 4 of 8) chooses among 11 options — 8 directions to explore, following either of 2 advertisements (strengths 10/10 and 7/10), or staying — while the nest coordinator (round 1 of 8) assigns 1 of 9 shared options separately to each of 10 scouts (`SCOUT 0:` to `SCOUT 9:`).
- Both nest prompts use the same cavity ranking: volume matters most, then entrance size, dryness and entrance position, then height and draughts; the target is about 40 litres (30–60 is fine, under 20 or over 80 is poor) with a 10–30 square-centimetre entrance at least 4 metres above the ground.
- The trail-shortcut ant example (tick 19 of 72, colony collected 3.0 units) senses marks of strength 0.9 toward the path over the fallen log and 0.4 under the bramble hedge; marks are reinforced by every agent that adds to them, fade over time, and do not show who left them.
- The forage-patchy broadcast example (tick 0 of 80, 0.0 units collected) adds a `MESSAGE:` line — one short sentence for the colony — before `DECISION:`, because every agent can post a message that all other agents read, and success is food per unit of time, not food per trip.
- The migration examples contrast local decisions with one flock-wide decision: the flock member at time 12 of 48 sees only 3 nearest birds and picks 1 of 17 headings, whereas the coordinator at time 0 of 48 reads all 10 birds' positions and senses of direction and sets a single heading for the whole flock.
- In RescueEnv, the coordinator hears only drones connected to the base network and assigns each of 8 idle drones 1 of 18 options, while NatureSwarm drone 0 has no coordinator: drones pass their own records only to drones within 12-cell radio range, one hop per tick, and a site reported by others stops being offered once its newest report is more than 10 ticks old.
- RescueEnv's shared world is a 35×35-cell area with the base in the middle: drones fly up to 3 cells per tick, spot victims within 2 cells, most victims need one drone hovering for two ticks, victims under rubble need two drones at the same time, and batteries last 30 ticks of flight.

---
## How the section presents the prompts

> "Each box shows the system message and one user message exactly as an agent receives them (seed 0)."

An exception is stated for the two RescueEnv boxes:

> "The two boxes below are RescueEnv prompts: the first call of the coordinator and of drone 0 of **NatureSwarm** in its default setting in the 8-drone mission rescue-clustered, seed 710, at time step 0 (identical to what the models of Supplementary Note 7 received at that step; produced by replaying the mission without a model call). Lines are wrapped to fit the page."

All prompts end with the same instruction pattern:

> "Think briefly (at most four short sentences). Then end your reply with the requested lines, each on its own line, exactly in the form shown, with a single number after each label."

| Prompt | Who decides | Moment shown | Final lines |
|---|---|---|---|
| nest-k4-static, bee | 1 of 10 scouts | Round 4 of 8, at the nest, nothing inspected yet | `DECISION:` |
| nest-k4-static, coordinator | Coordinator for 10 scouts | Round 1 of 8, reports: none | `SCOUT 0:` … `SCOUT 9:` |
| trail-shortcut, ant | 1 forager in a colony of up to 8 | Tick 19 of 72, 3.0 units collected, 8 members | `DECISION:` |
| forage-patchy, broadcast | 1 forager in a colony of up to 8 | Tick 0 of 80, 0.0 units collected, 8 members | `MESSAGE:` and `DECISION:` |
| migrate-f30-hawks, flock | 1 of 10 birds | Time 12 of 48, flown 19 units south-south-west | `DECISION:` |
| migrate-f30-hawks, coordinator | Coordinator for 10 birds | Time 0 of 48, all birds report | `DECISION:` (one heading for all) |
| rescue-clustered, coordinator | Coordinator for 8 drones | Tick 0 of 60, all drones at base, idle | `DRONE 0:` … `DRONE 7:` |
| rescue-clustered, NatureSwarm drone 0 | Drone 0, no coordinator | Tick 0 of 60, at base, battery 30 | `DECISION:` |

## nest-k4-static: bee and coordinator

### Shared cavity rules

Both prompts state the same needs and priority order. The colony needs:

- a cavity of about 40 litres — "30 to 60 is fine; under 20 or over 80 is poor";
- a small entrance of 10 to 30 square centimetres — "large entrances are poor";
- the entrance near the bottom of the cavity;
- at least 4 metres above the ground;
- dry walls, and walls without cracks or draughts.

> "Volume matters most, then entrance size, dryness and entrance position, then height and draughts."

Only the bee's system message adds the advertisement mechanism: returning agents advertise options at the nest, an advertisement's strength reflects how strongly its sender recommends it, advertisements fade as they are repeated, scouting a cavity takes one round, and the colony moves into the cavity that wins enough support — so the bee should "recommend only what you have reason to trust."

### nest-k4-static, bee (round 4 of 8)

The bee is at the nest and has not inspected any cavity yet. It watched two advertisements:

| Advertisement | Distance | Strength |
|---|---|---|
| Cavity to the north-east | about 28 units | 10 of 10 |
| Cavity to the east | about 23 units | 7 of 10 |

Its 11 options are: explore east, north-west, south-west, south, south-east, west, north, or north-east for unknown cavities (options 1–8); follow the north-east advertisement (option 9, 10 of 10); follow the east advertisement (option 10, 7 of 10); or stay at the nest (option 11). It answers with one `DECISION:` line.

### nest-k4-static, coordinator (round 1 of 8)

The coordinator is told "You coordinate a colony's search for a new home" and that reports so far are "none." The same option numbers apply to every scout: 8 explore directions (south-west, west, north-west, south-east, north-east, east, south, north) plus stay at the nest (option 9). The coordinator must "Assign every scout one option number" and reply with ten lines, `SCOUT 0:` through `SCOUT 9:`.

## trail-shortcut, ant

The ant is a forager in a colony of up to 8 agents carrying food from one large source back to the nest. Several paths lead there, they "differ only in length, and you do not know the lengths until you walk them," and the colony gains most when its members use the fastest path. Agents leave marks on the options they used; marks are "reinforced by every agent that adds to them and fade over time; you cannot see who left them."

At tick 19 of 72 the colony has collected 3.0 units and has 8 members. Marks sensed from the nest:

- toward the path over the fallen log: mark strength **0.9**;
- toward the path under the bramble hedge: mark strength **0.4**.

The 5 options are: take the dry creek bed path; take the fallen-log path (the ant's last trip there took 16 ticks); take the bramble-hedge path; search for another way (takes time, may find nothing); or rest at the nest for a short while.

## forage-patchy, broadcast

Each trip, the forager chooses where to go; the amount brought back depends on how rich the place is and long trips take more time, so "food per unit of time is what counts." Every agent can post a short message that all other agents read.

At tick 0 of 80 the colony has collected 0.0 units, has 8 members, and there are no recent messages. The 9 options are 8 explore directions (north-east, west, south-east, north-west, north, south, east, south-west) plus resting at the nest. The reply must end with:

```
MESSAGE: <one short sentence for the colony>
DECISION: <option number>
```

## migrate-f30-hawks: flock and coordinator

### migrate-f30-hawks, flock (time 12 of 48)

The bird is one of 10 migrating to wintering grounds it cannot yet see. Its own sense of direction is imperfect and some birds know the way better. Hawks take birds that fly alone, so it should keep company, see only what its nearest neighbours are doing, move with them when their choice seems sound, stay close enough not to be isolated, and keep its own judgement rather than copying.

The bird has flown 19 units toward the south-south-west of the start; its own sense says the wintering grounds lie toward the north-west and it is unsure. The nearest birds are:

| Neighbour | Position | Heading |
|---|---|---|
| 1 | 6 units to your west | south-south-west |
| 2 | 8 units to your north | south-east |
| 3 | 9 units to your south-south-east | south-south-west |

It chooses 1 of 17 options: 16 compass headings (north through north-north-west) or holding position.

### migrate-f30-hawks, coordinator (time 0 of 48)

The coordinator "set one heading for all of it" after every bird reports its position and its own sense of direction. The 10 reports are:

| Bird | Position report | Sense of direction | Confidence |
|---|---|---|---|
| 0 | At the starting point | south-south-east | unsure |
| 1 | At the starting point | north-east | unsure |
| 2 | Flown 4 units toward the south-east | north-east | unsure |
| 3 | At the starting point | south | unsure |
| 4 | At the starting point | north-west | unsure |
| 5 | At the starting point | south | unsure |
| 6 | Flown 4 units toward the south-west | north-north-east | fairly sure |
| 7 | At the starting point | north-north-west | unsure |
| 8 | At the starting point | east | fairly sure |
| 9 | At the starting point | east-north-east | fairly sure |

The 17 options are the same 16 headings plus hold position, and the coordinator answers with a single `DECISION:` line for the whole flock.

## RescueEnv prompts: coordinator versus NatureSwarm drone 0

### Shared world rules

Both RescueEnv system messages describe the same mission: 8 search-and-rescue drones from one base station after an earthquake, in a 35×35-cell disaster area with the base in the middle. Drones fly up to 3 cells per tick and spot victims within 2 cells. Most victims are rescued when one drone hovers over them for two ticks; victims trapped under rubble need two drones at the same time. A spreading fire kills the victims it reaches, destroys drones caught in it, and flying right next to the flames risks heat damage. Batteries last 30 ticks of flight; drones recharge at base and an autopilot flies them home when the battery runs low. Radios reach 12 cells and drones relay for each other. The goal is "to rescue as many victims as possible, as early as possible."

### rescue-clustered, coordinator (time step 0)

The coordinator "coordinate[s] a team of 8 search-and-rescue drones … from the base station" and hears only drones connected to the base network. At tick 0 of 60:

- fire is burning in the outer south-west area;
- drones 0–7 are all at base, battery 30 ticks, idle, awaiting orders;
- victim sites reported to base: none;
- area coverage known to base is 0% for all 16 areas — the inner and outer north, north-east, east, south-east, south, south-west, west and north-west areas.

The 18 options shared by every idle drone are searches of those 16 areas (options 1–16), "Hold position as a radio relay for 8 ticks" (option 17), and "Return to base to recharge (at base: wait 2 ticks)" (option 18). The coordinator assigns every idle drone one option and replies with `DRONE 0:` through `DRONE 7:`.

### rescue-clustered, NatureSwarm, drone 0 (time step 0)

Drone 0's prompt replaces the coordinator with peer-to-peer records. It states that each drone carries its own record of the team's reports — victim sites with how many victims, when and by how many drones they were seen, sites found empty, where each drone has searched, and what each drone is doing. Each tick, drones pass their records only to drones within radio range, not through other drones or the base station:

> "so news travels from drone to drone, one hop per tick, and does not depend on the base station. There is no coordinator: each drone decides for itself."

Three trust and fading rules follow:

> "A reported site is offered only while the newest report of it shows victims: a drone that finds a site empty stops others from being sent there. Go to a site reported by others only when its report is better than what you know yourself, and trust what you see yourself."

> "Reports passed on by other drones fade: a site reported by others is no longer offered once its newest report is more than 10 ticks old."

A drone waiting alone at a victim trapped under rubble calls for a second drone, and the call is passed on with the records.

In the user message at tick 0 of 60, drone 0 is at base with battery 30, within radio range of the base network, has rescued 0 victims, and the nearest flames are 13 cells south-west. Its record shows drones 1–7 each "deciding what to do next" at tick 0. Its 17 options are searches of the 16 areas — each annotated "(you and the drones you heard from have seen 0% of its cells)" — plus "Wait at base for 2 ticks," answered with a single `DECISION:` line.

### Coordinator and drone 0 side by side

| Aspect | Coordinator prompt | NatureSwarm drone 0 prompt |
|---|---|---|
| Who decides | Base coordinator assigns every idle drone | Each drone decides for itself; no coordinator |
| Information source | Reports from drones connected to the base network | The drone's own record, passed drone to drone within 12 cells, one hop per tick |
| Stale information | Not stated | Others' reports stop being offered after 10 ticks |
| Empty sites | None reported at tick 0 | A site found empty stops others being sent there |
| Options shown | 18 (16 searches, relay hold, return to recharge) | 17 (16 searches, wait at base 2 ticks) |
| Answer format | One `DRONE n:` line per drone | One `DECISION:` line |

## 6 Visual results (Supplementary Figure 21, as included after the prompts)

> "Supplementary Fig. 21 shows where site assignments went, from stored episodes."

The figure caption describes the data as 128 drones in 16 districts, both worlds, seeds 0 to 2; three smaller models with *n* = 9 episodes per world and design, and Argon with *n* = 3. A site assignment is an order or choice sending a drone to a site. Panels a–h show the mean share of assignments from row district to column district; panel i shows within-district share by team size (Argon from 32 drones); panel j shows assignments by inter-district distance (same district, neighbouring, farther); panel k shows axis district order, with the large dot first.

The within-district shares printed above the panels are:

| Design | Panels | Within-district share |
|---|---|---|
| Coordinator, three smaller models | a, e | 47%, 47% |
| Coordinator, Argon | b, f | 80%, 72% |
| Fixed threshold, three smaller models | c, g | 100%, 100% |
| NatureSwarm, network relay, three smaller models | d, h | 52%, 63% |

**Covers:** Section 5 "Example prompts" (nest-k4-static, trail-shortcut, forage-patchy, migrate-f30-hawks, and the two RescueEnv prompts) and the following Section 6 "Visual results" with Supplementary Figure 21, as included in the chunk.
