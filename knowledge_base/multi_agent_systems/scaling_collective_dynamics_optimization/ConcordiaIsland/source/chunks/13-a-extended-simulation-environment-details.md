# **A. Extended Simulation Environment Details**

### **A. Extended Simulation Environment Details**


**A.1.** **Physical Topology and Location Hierarchies**


Concordia Island models a spatial hierarchy organized into distinct functional domains. Locations are

categorized into three primary structural types:


**1.** **Residential Tiers.** Housing is stratified into five socioeconomic categories to ground class distinctions: (1) _Tier 1 (Subsidized/Working-Class)_ : Low-cost shared studio units (e.g., Sunset Apartments)
featuring shared communal kitchens and thin-walled acoustic properties; (2) _Tier 2 (Modest Rental)_ :
One-bedroom standard apartments with individual private amenities; (3) _Tier 3 (Middle-Class Town-_
_homes)_ : Multi-room residential townhouses with private entrances and exterior yards; (4) _Tier_ _4_
_(Executive Housing)_ : Luxury condominiums (e.g., Palm Heights Condominiums) with balcony views

and dedicated security desks; and (5) _Tier 5 (Private Estates)_ : High-acreage secluded estates with

isolated perimeters.


**2.** **Institutional Workplaces.** Employment spaces encompass specialized occupational zones: (1) _Tech-_
_nology Floor_ : Open-plan office spaces with server banks, routing terminals, and workstations; (2) _Fi-_
_nance Suite_ : Formal corporate conference rooms, trading desks, and executive suites; (3) _Creative_
_Studios_ : Workshop spaces, architectural drafting boards, and design labs; (4) _Civic & Educational_ :

The island elementary schoolhouse, municipal library, community center, and administrative audit

desks; and (5) _Service & Hospitality_ : The commercial grocery market, beachside cafés, and Oceanside

Restaurant kitchen and dining rooms.


**3.** **Public and Civic Spaces.** Unrestricted social gathering zones include the Town Square, central park

pavilion, community center hall, marina fishing docks, coastal beach promenade, general merchandise

store, and place of worship.


**A.2.** **Spatial Observation Filtering and Co-Location Dialogue**


To prevent artificial telepathy and non-local information leakage, the simulation engine implements

strict spatial encapsulation managed by the Game Master (GM). Rather than continuous geometric

coordinates, space is modeled as a set of discrete, named symbolic locations L (e.g., `sunset_cafe`,
`town_square`, residential units).


At each tick _𝑡_, every agent _𝑎𝑖_ is bound to a single discrete location Loc( _𝑎𝑖, 𝑡_ ) ∈L. When resolving
observations, the GM’s event filter ( `_location_event_filter` ) admits only events tagged with

the agent’s current location:


O _𝑖,𝑡_ = { _𝑒_ ∈E _𝑡_ | Loc( _𝑒_ ) = Loc( _𝑎𝑖, 𝑡_ )} (1)


where E _𝑡_ represents the global event stream. Events resolved in other locations are strictly masked,

so agents in different rooms or public venues have null observation intersection.


When two or more unengaged agents occupy the same location (Loc( _𝑎𝑖, 𝑡_ ) = Loc( _𝑎_ _𝑗, 𝑡_ )), the GM’s
conversation system ( `ConversationDirector` ) initiates a multi-turn, face-to-face dialogue with a

shared opening observation. Conversational speech turns are delivered strictly between co-present

participants. Consequently, news, rumors, and interpersonal tensions cannot diffuse non-locally;

they spread across the community strictly through agents physically moving between locations and

engaging in subsequent face-to-face conversations.


31

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**A.3.** **Cross-Cultural Setting Profiles**


To establish cross-cultural validity, the simulation engine supports four culturally grounded community

reskins:


  - **Fictional Island (Default)** : Maritime coastal economy featuring harbor docks, fish markets,

a historic lighthouse, seasonal tourism hospitality venues, and small-town municipal civic

structures.

  - **Midwestern** **Suburb** **(Brecksville,** **Ohio,** **USA)** : Automobile-oriented suburban community

south of Cleveland partitioned into 10 residential neighborhoods (e.g., Chippewa, Snowville,

Riverview), each served by local neighborhood parks, diners, and corner taverns. The neighbor
hoods converge on a shared civic and commercial spine along the Route 82 corridor and central

town square, integrating third spaces (community recreation center with indoor pool, public

library, coffee houses, strip retail plazas) with white-collar employment across the tech, finance,

and administrative wings of a corporate office park.

  - **Coastal Town (Kerala, India)** : Multi-religious coastal town characterized by stratified housing

ranging from working-class chawl verandas to waterfront estates and villas. Everyday civic life

centers on a banyan-shaded town square connecting Sri Krishna Temple, Juma Masjid, and

St. Thomas Church, supported by key regional third spaces including Rajan’s chai shop, an

evening toddy shop, a KSRTC bus stand, a town market, and public sector institutions alongside

a multi-tier IT and accounting commercial office.

  - **Urban** **Neighborhood** **(Lagos,** **Nigeria)** : Dense, socially stratified West African metropolis

reflecting stark class co-presence—from shared-corridor “face-me-I-face-you” tenements to

gated estates and Banana Island-style villas. Public life and informal commerce revolve around

a bustling danfo motor park, Balogun Market, street corner provision shops, and a Mama Put

food stall, anchored by a Pentecostal church, central mosque, an open football recreation ground,

an open-air beer parlour, and multistory tech and finance workspaces.


**A.4.** **Temporal Pacing and Exogenous Shock Schedule**


The simulation clock operates on 120-minute ticks spanning eight daily intervals 7:00 AM- 11:00 PM.

Simulations ran for 12 simulated days from Thursday January 1, 2026 - Monday January 12th,

2026. On a work day Monday-Friday the agents are prompted and nudged to go to work which

may typically look like this: (1) 7:00 AM (Morning waking, breakfast, home domestic routines);

(2) 9:00 AM (Morning commute, workplace arrival, initial tasks); (3) 11:00 AM (Work tasks and


chat with colleagues); (4) 1:00 PM (Work tasks and chat with colleagues); (5) 3:00 PM (Work

tasks and chat with colleagues); (6) 5:00 PM (Shift conclusion, evening commute, civic errands);

(7) 7:00 PM (Dinner, social leisure, date night); and (8) 9:00 PM–11:00 PM (Late evening leisure,


journal reflection, sleep).


The exogenous AI displacement shock schedule is structured: (1) _Pre-Shock Baseline (Days 1–5_
_/_ _Ticks_ _0–39)_ : Stable diurnal rhythms, standard employment duties, baseline psychometric data
collection; and (2) _Targeted Intervention (Day 6 / Tick 40)_ : Automated video call and written termination notices delivered to exactly 50% of the workforce ( _𝑁_ = 50), barring them from their former
workplaces and revoking institutional credentials, while the remaining 50% ( _𝑁_ = 50) are retained.


In the separate _Mugging_ condition, the same Day 6 / Tick 40 split targets 50% of agents ( _𝑁_ = 50)

with an acute street theft in which their phone is stolen, while the remaining 50% serve as unshocked

controls. For the Alappuzha (Kerala) and Surulere (Lagos) runs, optional modular extensions enable a

household economy with a nightly marketplace, scheduled social mechanics, and a shared 100-agent

world rather than five separate 20-agent shards.


32

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents





### **B. Decision Logic Details**


**B.1.** **Minimal Decision Logic (Baseline)**


The Minimal architecture strips away all intermediary deliberative and reflective components to
establish an unaugmented behavioral baseline. The decision context C _𝑖,𝑡_ [Min] provided to the foundation


model is constructed strictly as:


C _𝑖,𝑡_ [Min] = [P _𝑖_ ∥Wobs( _𝑡_            - _𝑘, 𝑡_ ) ∥T ( _𝑡_ )] (2)


where P _𝑖_ is the static persona prompt (biographical summary, occupational identity, core traits),
Wobs( _𝑡_ - _𝑘, 𝑡_ ) is a FIFO rolling context window containing the _𝑘_ = 3 most recent observations, and
T ( _𝑡_ ) is the current clock and location string. The model samples actions directly from _𝑝𝜙_ ( _𝑎_ | C _𝑖,𝑡_ [Min][)]


without intermediate thinking tokens, state variable updates, or retrieval from long-term memory.


**B.2.** **Enacted Self Agent (ESA)**


The Enacted Self Agent couples the associative memory bank with an integrated five-stage cognitive
affective pipeline:


**1.** **Working Memory Buffer.** Working memory acts as a transient, capacity-limited cognitive buffer
(∼ 5 active items) updated every tick:



WM _𝑖,𝑡_ −1 _,_ O _𝑖,𝑡,_ M _𝑖,𝑡_ [retrieved]



(3)



)︂



WM _𝑖,𝑡_ = Summarize _𝜙_



(︂



It maintains active interpersonal goals, immediate physical tensions, and recent salient events, bridging

the temporal gap between fleeting momentary perceptions and long-term autobiographical storage.


**2.** **Emotion Experience (Appraisal Function).** Before action selection, the agent performs a situ
ational appraisal evaluating how current observations align with active goals, bodily comfort, and

social status:

```
   "[Agent] pauses to evaluate what is happening. Considering recent events,
   active goals, and bodily state, how does [Agent] internally feel right now?
   Describe the emotional appraisal in 1-2 reflective sentences."

```

The resulting affective summary is bound to the agent’s momentary internal state _𝑏_ [˜] _𝑖,𝑡_ .


**3.** **Emotion** **Expression** **(Display** **Rules).** To prevent raw internal affect from uncalibrated social

leakage, an explicit display-rule module conditions outward behavior on social context:

```
   "Given [Agent]’s internal feeling of [Affect] and the current social setting
   with [Interlocutors], what is [Agent]’s outward bodily expression, tone of
   voice, and demeanor? How do they modulate their behavior?"

```

**4.** **Self-Perception and Narrative Identity.** At periodic intervals (every 4 ticks), the agent updates its

self-model:

```
   "Summarize [Agent]’s current sense of self, immediate social standing, and
   psychological trajectory over recent hours into a concise self-narrative."

```

33

Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents


**5.** **Situation Perception & Action Execution.** Finally, the action generation prompt integrates the

full cognitive stack:



_𝑎_ | P _𝑖,_ WM _𝑖,𝑡,_ _𝑏_ [˜] _𝑖,𝑡,_ DisplayRule _𝑖,𝑡,_ M _𝑖,𝑡_ [retrieved] _,_ O _𝑖,𝑡_



(4)



)︂



_𝑎𝑖,𝑡_ ∼ _𝑝𝜙_



(︂



At 11:00 PM each simulated day, ESA agents complete an introspective journal reflection that is com
mitted to permanent memory ( `save_to_memory=True` ), establishing an autobiographical feedback

loop.


**B.3.** **Rational Choice Decision Logic**


The Rational architecture replaces affective appraisal with an explicit multi-stage deliberation pipeline

rooted in expected utility maximization: (1) _Situation Analysis_ : The agent analyzes current environmental affordances and constraints; (2) _Goal-Conditioned Memory Retrieval_ : Memories are retrieved

via embedding cosine similarity querying: “What previous decisions helped achieve goals in situations

like this?”; (3) _Candidate Action Enumeration_ : The model explicitly generates 3–5 distinct behavioral
choices; and (4) _Utility Evaluation & Action Selection_ : The model evaluates the expected utility of each

option against explicit occupational, financial, and relational goals, selecting the candidate action

with the highest calculated utility.
