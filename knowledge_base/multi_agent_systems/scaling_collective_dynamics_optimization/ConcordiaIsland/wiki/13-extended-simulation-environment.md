> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A. Extended Simulation Environment Details
**In one sentence:** Appendix A specifies Concordia Island's five-tier residential, workplace, and public-space hierarchy enforced by Game-Master location-only observation filtering and co-present dialogue, four cultural reskins, and a 120-minute-tick 12-day schedule with a Day 6 shock, followed in the chunk by Minimal, Enacted Self, and Rational decision logics.
## Key points
- Housing is stratified into five socioeconomic tiers, from Tier 1 subsidized/working-class shared studios with communal kitchens and thin walls to Tier 5 private estates with isolated perimeters, grounding class distinctions in physical location.
- Locations fall into three structural types — residential tiers, five categories of institutional workplace, and unrestricted public/civic spaces — so occupation, class, and social life are encoded in where an agent can be.
- To prevent artificial telepathy, space is discrete named locations rather than continuous coordinates, and each agent at tick *t* observes only events at its own location, giving agents in different locations a null observation intersection.
- Dialogue is initiated by the `ConversationDirector` only among unengaged co-present agents, so news, rumors, and tensions spread solely when agents physically move between locations and talk face-to-face.
- Four settings reskin the same structure: the default Fictional Island, a 10-neighborhood Midwestern suburb (Brecksville, Ohio), a multi-religious Coastal Town (Kerala, India), and a dense stratified Urban Neighborhood (Lagos, Nigeria).
- The clock uses 120-minute ticks across eight daily intervals from 7:00 AM to 11:00 PM, running 12 simulated days from Thursday January 1, 2026 to Monday January 12, 2026, with weekday agents prompted toward a workday rhythm.
- After a Days 1–5 (Ticks 0–39) baseline, Day 6 / Tick 40 exactly 50% of the workforce (*N* = 50) receives termination notices and loses workplace access and credentials, while the remaining 50% (*N* = 50) is retained; the Mugging condition instead targets 50% (*N* = 50) with phone theft against 50% unshocked controls.
- The chunk continues into decision logic: Minimal uses only persona, the *k* = 3 most recent observations, and clock/location; the Enacted Self Agent adds a five-stage affective pipeline with ~5-item working memory updated every tick and self-narrative every 4 ticks; Rational enumerates 3–5 candidate actions and selects the highest expected utility.
---
## A.1. Physical Topology and Location Hierarchies

Concordia Island models a spatial hierarchy organized into distinct functional domains, categorized into three primary structural types.

### Residential tiers

Housing is stratified into five socioeconomic categories to ground class distinctions:

| Tier | Category | Housing form and features |
|---|---|---|
| Tier 1 | Subsidized / Working-Class | Low-cost shared studio units (e.g., Sunset Apartments) featuring shared communal kitchens and thin-walled acoustic properties |
| Tier 2 | Modest Rental | One-bedroom standard apartments with individual private amenities |
| Tier 3 | Middle-Class Townhomes | Multi-room residential townhouses with private entrances and exterior yards |
| Tier 4 | Executive Housing | Luxury condominiums (e.g., Palm Heights Condominiums) with balcony views and dedicated security desks |
| Tier 5 | Private Estates | High-acreage secluded estates with isolated perimeters |

### Institutional workplaces

Employment spaces encompass specialized occupational zones:

| Workplace | Contents |
|---|---|
| Technology Floor | Open-plan office spaces with server banks, routing terminals, and workstations |
| Finance Suite | Formal corporate conference rooms, trading desks, and executive suites |
| Creative Studios | Workshop spaces, architectural drafting boards, and design labs |
| Civic & Educational | The island elementary schoolhouse, municipal library, community center, and administrative audit desks |
| Service & Hospitality | The commercial grocery market, beachside cafés, and Oceanside Restaurant kitchen and dining rooms |

### Public and civic spaces

Unrestricted social gathering zones include the Town Square, central park pavilion, community center hall, marina fishing docks, coastal beach promenade, general merchandise store, and place of worship.

## A.2. Spatial Observation Filtering and Co-Location Dialogue

To prevent artificial telepathy and non-local information leakage, the simulation engine implements strict spatial encapsulation managed by the Game Master (GM). Rather than continuous geometric coordinates, space is modeled as a set of discrete, named symbolic locations *L* (e.g., `sunset_cafe`, `town_square`, residential units).

At each tick *t*, every agent *aᵢ* is bound to a single discrete location Loc(*aᵢ*, *t*) ∈ *L*. When resolving observations, the GM's event filter (`_location_event_filter`) admits only events tagged with the agent's current location:

> *Oᵢ,ₜ = { e ∈ Eₜ | Loc(e) = Loc(aᵢ, t) }* (1)

where *Eₜ* represents the global event stream. Events resolved in other locations are strictly masked, so agents in different rooms or public venues have null observation intersection.

When two or more unengaged agents occupy the same location (Loc(*aᵢ*, *t*) = Loc(*aⱼ*, *t*)), the GM's conversation system (`ConversationDirector`) initiates a multi-turn, face-to-face dialogue with a shared opening observation. Conversational speech turns are delivered strictly between co-present participants. Consequently, news, rumors, and interpersonal tensions cannot diffuse non-locally; they spread across the community strictly through agents physically moving between locations and engaging in subsequent face-to-face conversations.

## A.3. Cross-Cultural Setting Profiles

To establish cross-cultural validity, the simulation engine supports four culturally grounded community reskins:

| Setting | Profile |
|---|---|
| **Fictional Island (Default)** | Maritime coastal economy featuring harbor docks, fish markets, a historic lighthouse, seasonal tourism hospitality venues, and small-town municipal civic structures. |
| **Midwestern Suburb (Brecksville, Ohio, USA)** | Automobile-oriented suburban community south of Cleveland partitioned into 10 residential neighborhoods (e.g., Chippewa, Snowville, Riverview), each served by local neighborhood parks, diners, and corner taverns. The neighborhoods converge on a shared civic and commercial spine along the Route 82 corridor and central town square, integrating third spaces (community recreation center with indoor pool, public library, coffee houses, strip retail plazas) with white-collar employment across the tech, finance, and administrative wings of a corporate office park. |
| **Coastal Town (Kerala, India)** | Multi-religious coastal town characterized by stratified housing ranging from working-class chawl verandas to waterfront estates and villas. Everyday civic life centers on a banyan-shaded town square connecting Sri Krishna Temple, Juma Masjid, and St. Thomas Church, supported by key regional third spaces including Rajan's chai shop, an evening toddy shop, a KSRTC bus stand, a town market, and public sector institutions alongside a multi-tier IT and accounting commercial office. |
| **Urban Neighborhood (Lagos, Nigeria)** | Dense, socially stratified West African metropolis reflecting stark class co-presence — from shared-corridor "face-me-I-face-you" tenements to gated estates and Banana Island-style villas. Public life and informal commerce revolve around a bustling danfo motor park, Balogun Market, street corner provision shops, and a Mama Put food stall, anchored by a Pentecostal church, central mosque, an open football recreation ground, an open-air beer parlour, and multistory tech and finance workspaces. |

## A.4. Temporal Pacing and Exogenous Shock Schedule

The simulation clock operates on 120-minute ticks spanning eight daily intervals 7:00 AM–11:00 PM. Simulations ran for 12 simulated days from Thursday January 1, 2026 – Monday January 12th, 2026.

On a work day Monday–Friday the agents are prompted and nudged to go to work, typically:

| # | Time | Activity |
|---|---|---|
| 1 | 7:00 AM | Morning waking, breakfast, home domestic routines |
| 2 | 9:00 AM | Morning commute, workplace arrival, initial tasks |
| 3 | 11:00 AM | Work tasks and chat with colleagues |
| 4 | 1:00 PM | Work tasks and chat with colleagues |
| 5 | 3:00 PM | Work tasks and chat with colleagues |
| 6 | 5:00 PM | Shift conclusion, evening commute, civic errands |
| 7 | 7:00 PM | Dinner, social leisure, date night |
| 8 | 9:00 PM–11:00 PM | Late evening leisure, journal reflection, sleep |

The exogenous AI displacement shock schedule is structured:

| Phase | Timing | Treatment |
|---|---|---|
| Pre-Shock Baseline | Days 1–5 / Ticks 0–39 | Stable diurnal rhythms, standard employment duties, baseline psychometric data collection |
| Targeted Intervention | Day 6 / Tick 40 | Automated video call and written termination notices delivered to exactly 50% of the workforce (*N* = 50), barring them from their former workplaces and revoking institutional credentials, while the remaining 50% (*N* = 50) are retained |

In the separate *Mugging* condition, the same Day 6 / Tick 40 split targets 50% of agents (*N* = 50) with an acute street theft in which their phone is stolen, while the remaining 50% serve as unshocked controls.

For the Alappuzha (Kerala) and Surulere (Lagos) runs, optional modular extensions enable a household economy with a nightly marketplace, scheduled social mechanics, and a shared 100-agent world rather than five separate 20-agent shards.

## B. Decision Logic Details (chunk continuation)

The chunk continues past Appendix A into Appendix B, covering B.1–B.3.

### B.1. Minimal Decision Logic (Baseline)

The Minimal architecture strips away all intermediary deliberative and reflective components to establish an unaugmented behavioral baseline. The decision context *Cᵢ,ₜ*[Min] provided to the foundation model is constructed strictly as:

> *Cᵢ,ₜ*[Min] = [*Pᵢ* ∥ *Wobs(t−k, t)* ∥ *T(t)*] (2)

where *Pᵢ* is the static persona prompt (biographical summary, occupational identity, core traits), *Wobs(t−k, t)* is a FIFO rolling context window containing the *k* = 3 most recent observations, and *T(t)* is the current clock and location string. The model samples actions directly from *pφ(a | Cᵢ,ₜ*[Min]) without intermediate thinking tokens, state variable updates, or retrieval from long-term memory.

### B.2. Enacted Self Agent (ESA)

The Enacted Self Agent couples the associative memory bank with an integrated five-stage cognitive affective pipeline:

1. **Working Memory Buffer.** Working memory acts as a transient, capacity-limited cognitive buffer (~5 active items) updated every tick, maintaining active interpersonal goals, immediate physical tensions, and recent salient events, bridging the temporal gap between fleeting momentary perceptions and long-term autobiographical storage. Its update combines the previous working memory, the current observation, and retrieved memory: *WMᵢ,ₜ = Summarizeφ(WMᵢ,ₜ₋₁, Oᵢ,ₜ, Mᵢ,ₜ*[retrieved]) (3).
2. **Emotion Experience (Appraisal Function).** Before action selection, the agent performs a situational appraisal evaluating how current observations align with active goals, bodily comfort, and social status:

   > "[Agent] pauses to evaluate what is happening. Considering recent events, active goals, and bodily state, how does [Agent] internally feel right now? Describe the emotional appraisal in 1-2 reflective sentences."

   The resulting affective summary is bound to the agent's momentary internal state *b̃ᵢ,ₜ*.

3. **Emotion Expression (Display Rules).** To prevent raw internal affect from uncalibrated social leakage, an explicit display-rule module conditions outward behavior on social context:

   > "Given [Agent]'s internal feeling of [Affect] and the current social setting with [Interlocutors], what is [Agent]'s outward bodily expression, tone of voice, and demeanor? How do they modulate their behavior?"

4. **Self-Perception and Narrative Identity.** At periodic intervals (every 4 ticks), the agent updates its self-model:

   > "Summarize [Agent]'s current sense of self, immediate social standing, and psychological trajectory over recent hours into a concise self-narrative."

5. **Situation Perception & Action Execution.** Finally, the action generation prompt integrates the full cognitive stack — persona *Pᵢ*, working memory *WMᵢ,ₜ*, internal state *b̃ᵢ,ₜ*, display rules, retrieved memory *Mᵢ,ₜ*[retrieved], and observation *Oᵢ,ₜ* — to sample the action *aᵢ,ₜ ∼ pφ(a | Pᵢ, WMᵢ,ₜ, b̃ᵢ,ₜ, DisplayRuleᵢ,ₜ, Mᵢ,ₜ*[retrieved], Oᵢ,ₜ)* (4).

At 11:00 PM each simulated day, ESA agents complete an introspective journal reflection that is committed to permanent memory (`save_to_memory=True`), establishing an autobiographical feedback loop.

### B.3. Rational Choice Decision Logic

The Rational architecture replaces affective appraisal with an explicit multi-stage deliberation pipeline rooted in expected utility maximization: (1) *Situation Analysis*: the agent analyzes current environmental affordances and constraints; (2) *Goal-Conditioned Memory Retrieval*: memories are retrieved via embedding cosine similarity querying: "What previous decisions helped achieve goals in situations like this?"; (3) *Candidate Action Enumeration*: the model explicitly generates 3–5 distinct behavioral choices; and (4) *Utility Evaluation & Action Selection*: the model evaluates the expected utility of each option against explicit occupational, financial, and relational goals, selecting the candidate action with the highest calculated utility.

**Covers:** Appendix A (A.1–A.4), plus the chunk's continuation into Appendix B (B.1–B.3) on decision logic.
