> [[index|Wiki]] | [[summary|Summary]]

# $τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains — Digest

## 1. [[wiki/01-overview-and-motivation|τ-bench: Overview and Motivation]]

**In one sentence:** τ-bench tests language agents in simulated customer-service conversations with an LM-played user, domain API tools and a policy document, scores them by comparing the final database state to a goal state, and introduces pass^k to show that even gpt-4o is unreliable (under 50% success, pass^8 under 25% in retail).

## Key points
- Existing benchmarks do not test agents on interaction with human users or on following domain-specific rules, both vital for real-world deployment.
- τ-bench ("Tool-Agent-User Interaction Benchmark") emulates dynamic conversations between an LM-simulated user and an agent given domain-specific API tools and policy guidelines.
- Evaluation compares the database state at the end of a conversation with the annotated goal state. This is objective, yet allows stochastic variation, since the user may phrase the same request differently and reach the same end state.
- The new metric pass^k measures the reliability and robustness of agent behavior across k i.i.d. trials.
- gpt-4o with function calling gets pass^1 of ~61% on τ-retail and ~35% on τ-airline; pass^8 on τ-retail falls to ~25%.
- Failure analysis shows agents struggle with complex reasoning over databases, understanding and following ad-hoc policies, and handling compound (more than one) requests.
- Simple LM constructs (function calling, ReAct) perform poorly, pointing to a need for more sophisticated agent architectures.
- Two domains are built: τ-retail and τ-airline. Construction has three stages: manual schema and API design, LM-assisted generation of data entries, and manual scenario generation and verification for the user simulator.

## 2. [[wiki/02-related-work-and-benchmark-design|Related Work and Benchmark Design (ToolBench, MetaTool, τ-bench Framework)]]

**In one sentence:** Earlier tool-use benchmarks (ToolBench, MetaTool, ToolEmu) only test single-step interaction, so τ-bench instead models each task as a POMDP in which an agent talks to an LM-simulated user and a database through API tools under a domain policy, scores it by comparing the final database to one ground-truth state, and adds the pass^k metric to measure reliability.

## Key points
- ToolBench [22] and MetaTool [11] test function calling and propose ways to evaluate call accuracy; ToolEmu [16] uses LMs to emulate tool execution to expose safety risks. All of them only have a single-step user interaction, where the initial instruction contains all required information.
- τ-bench instead has the agent interact with human-like users to gather information and authorization; the user is simulated by gpt-4-0613, and stochastic LM sampling gives diverse yet faithful dialogue variations when a scenario is re-run, which is useful for testing agent consistency (§ 5.1).
- Prior LM user-simulation work (NPCs in text games [13], human-like societies [15], collaborative tasks [21], online shopping [6], web search [28]) showcased realistic simulation but never used it to benchmark agent reliability; τ-bench does.
- Each task is a POMDP (S, A, O, T, R, U) with S = S_db ⊗ S_user, A = A_db ∪ A_user, O = O_db ∪ O_user, reward R: S → [0, 1]; the agent also receives a domain policy document, described as partially describing the world model.
- The database is hidden from agent and user and changes only via deterministic Python API tools; the user sees only the user–agent conversation, not the agent–tool history, and ends the episode with "###STOP###".
- Reward r = r_action × r_output ∈ {0, 1}: the final database must equal the unique ground-truth database, and the agent's replies must contain all required output strings as substrings. It is fast and faithful but r = 1 is necessary, not sufficient (e.g. a return issued without explicit user confirmation violates policy).
- New metric pass^k = probability that all k i.i.d. trials of a task succeed (averaged over tasks), versus pass@k (at least one of k succeeds); unbiased estimators use c successes out of n trials. The default reported metric is pass^1 = pass@1 = E[r] = E[c/n].
- Key statistics: τ-retail has 500 users, 50 products, 1,000 orders, 7 write / 8 non-write tools, 115 tasks; τ-airline has 500 users, 300 flights, 2,000 reservations, 6 write / 7 non-write tools, 50 tasks.

## 3. [[wiki/03-benchmark-construction|Benchmark Construction and Main Experiments]]

**In one sentence:** τ-bench builds each domain in three mostly linear stages (manual design, LM-generated data, manual task annotation checked with agent runs) so that every task has exactly one correct database outcome, which allows simple database-state evaluation, and the first experiments show that even gpt-4o solves under half the tasks and is far from consistent.

## Key points
- Each domain has three stages: manual design of schema, APIs and policies; automatic data generation with gpt-4; manual task annotation and validation with agent runs.
- The key challenge in Stage III is making the user instruction lead to a unique database outcome. Authors iterate with gpt-4-turbo function-calling trials (more than 40 trials per τ-retail task) and check all tasks with zero or low success rates.
- Two domains are built: τ-retail (cancel, modify, return or exchange orders) and τ-airline (300 flights between 20 US cities, more complex policy with multi-hop constraints).
- Evaluation replaces subjective human judgment with simple database state comparison, trading slow careful annotation for fast, faithful evaluation.
- On pass^1 (Table 2), gpt-4o is best (retail 61.2, airline 35.2, avg 48.2). Open-weight models (llama-3-70b 14.6, mixtral-8x22b 24.7 avg) trail the best proprietary models.
- Native function calling consistently beats text-formatted ReAct and Act. ReAct beats Act, so reasoning traces help. Adding a "think" function to FC agents did not help.
- Reliability drops sharply with more trials: for the gpt-4o FC agent with over 60% average success, pass^8 is below 25%.
- Cost: with a gpt-4o agent and gpt-4 user on τ-retail, the agent costs $0.38 and the user simulation $0.23 per task, about 200 dollars per trial of all tasks. 95.9% of the agent cost is input prompt, mainly the long system prompt.

## 4. [[wiki/04-results-and-failure-analysis|Results and Failure Analysis]]

**In one sentence:** Manually reading 36 agent failures of the gpt-4o function-calling agent in τ-retail shows three failure types (wrong arguments or information ~55%, wrong decisions/rule breaking 25%, partial resolution of compound requests 19%), and the paper concludes that today's agents lack the consistency and rule-following needed for real-world use.

## Key points
- Of 115 gpt-4o FC agent trajectories in τ-retail (1 trial per task), 40 failed (pass^1 = 65.2%); 4 of those were caused by user-instruction typos or ambiguity (and then fixed), and the other 36 were agent errors.
- "Wrong argument or information" is the largest failure group (~55% of failures): the agent calls the right type of tool but fills arguments wrongly, omits required info, computes wrong info (e.g., total price), or gives incorrect info that derails the user.
- Weaker models hallucinate IDs much more: non-existent user/product/order/item IDs appear in 0.46 tool calls per task for gpt-4o FC, versus 2.08 (gpt-3.5-turbo FC) and 6.34 (gpt-3.5-turbo Act).
- "Wrong decision-making" (25% of failures) is a failure to understand domain rules; example: the policy says exchange/modify tools can be called only once, yet the agent exchanges one item first, so the second item is never exchanged.
- Removing the domain policy from the prompt barely hurts in τ-retail (gpt-4o 61.2 → 56.8, gpt-3.5 20.0 → 14.5) but hurts gpt-4o a lot in τ-airline (33.2 → 10.8), while gpt-3.5 drops only slightly there (10.8 → 9.6).
- "Partial resolution of compound requests" (19% of failures) grows with the number of database write actions in a task; agents omit early explicit requests or implicit actions (e.g., fixing addresses in all orders but checking only one).
- Discussion: τ-bench shows even SOTA LMs are far from reliable; the user simulator has limitations (typos, missing domain knowledge, limited LM reasoning), and there is implicit bias because the gpt-4-turbo FC agent was used to tune the user's system prompt.
- Suggested improvements: domain-specific fine-tuning or agent code scaffolding, better long-horizon memory, and focus on the right context facts when facts conflict.

## 5. [[wiki/05-references-and-limitations|References, Checklist, and Appendix A–B.1 (τ-bench)]]

**In one sentence:** This chunk finishes the τ-bench reference list (entries 5–29), gives the NeurIPS-style checklist (mostly "Yes"), and starts the appendix with a per-task difficulty plot (Figure 7), the database/API overview table (Table 4), and the first API code example.

## Key points
- The reference list covers entries [5]–[29]: code evaluation (Codex), tool-use benchmarks (MetaTool, AgentBench, SWE-bench, WebArena, WebShop, Berkeley function calling leaderboard), agent methods (ReAct, Reflexion, Toolformer, Tree of Thoughts, AutoGen), and user simulation papers (Yoon et al., Hu et al., Zhang et al. USimAgent, Schatzmann et al.).
- The author checklist answers "Yes" to: claims match scope, limitations described, negative societal impact discussed, ethics guidelines read, code/data released, training details given, error bars reported, compute reported, assets cited, licenses mentioned, new assets included.
- The checklist answers "N/A" to: theoretical results (no assumptions or proofs), consent for data, personally identifiable/offensive content, and all crowdsourcing/human-subject items.
- Appendix A (Figure 7): τ-bench tasks have "a well-balanced and diverse spectrum of difficulties"; the plot is used to find tasks with zero success and examine their annotations in a targeted way.
- Figure 7 shows the success rate of each τ-retail task, sorted by gpt-4-turbo success rate, for gpt-4-turbo, gpt-4-32k-0613, claude-3-opus and gpt-3.5-turbo; each task has at least 40 gpt-4-turbo trials so per-task rates are reliable.
- Table 4: τ-retail has 3 databases (users, products, orders), 6 read APIs, 7 write APIs, and non-DB APIs (calculate, transfer_to_human_agents). τ-airline has 3 databases (users, flights, reservations), 5 read APIs, 6 write APIs, and transfer_to_human_agents.
- The API design example, `exchange_delivered_order_items`, returns plain error strings: "Error: order not found", "Error: non-delivered order cannot be exchanged", and "Error: {item_id} not found" when requested items are missing from the order (the code is cut off at the end of this chunk).

## 6. [[wiki/06-appendix-retail-policy|Retail agent policy (appendix)]]

**In one sentence:** The appendix gives the exact exchange tool code and the full retail policy text (authentication, confirmation before database changes, one tool call at a time, and strict rules per order status), plus the start of the airline policy.

## Key points
- The agent must authenticate the user at the start (user id via email, or name + zip code), even if the user already gives a user id.
- Only one user per conversation is allowed; requests about any other user must be denied.
- Before any consequential database update (cancel, modify, return, exchange) the agent must list the action details and get an explicit "yes".
- The agent makes at most one tool call at a time and must not talk to the user in the same turn as a tool call; it must not invent information or give subjective recommendations.
- Transfer to a human agent happens "if and only if the request cannot be handled within the scope of your actions."
- Orders have four statuses (pending, processed, delivered, cancelled); actions are generally only allowed on pending or delivered orders.
- Modify-items and exchange tools can be called only once per order; modifying items changes the status to 'pending (items modifed)' and blocks further modify or cancel.
- The store has 50 product types, each with variant items; product ids and item ids are unrelated and must not be confused.

## 7. [[wiki/07-appendix-airline-policy|Appendix: Airline Policy (Book, Modify, Cancel, Refund) and Data Generation Start]]

**In one sentence:** The τ-airline agent policy lays out strict rules for booking, modifying, cancelling and compensating flight reservations (several of which the API does not enforce, so the agent must check them itself), and the appendix then begins the Stage II data-generation code for the users database.

## Key points
- Booking: a reservation holds at most 5 passengers, all on the same flights and cabin; the agent must collect first name, last name and date of birth for each, and payment is capped at one travel certificate, one credit card and three gift cards, all already in the user profile.
- Free checked bags depend on membership and cabin (regular: 0/1/2 for basic economy/economy/business; silver: 1/2/3; gold: 2/3/3); each extra bag costs $50.
- Travel insurance costs $30 per passenger and gives a full refund on cancellation for health or weather reasons; it must be offered at booking and cannot be added later.
- Modification: basic economy flights cannot be modified; other reservations can change flights but not origin, destination or trip type. Cabin can change for all reservations, but only for the whole reservation, and the user pays the price difference.
- Bags can be added but not removed; the number of passengers cannot change ("even a human agent cannot assist with" it).
- Cancellation: allowed within 24 hours of booking or if the airline cancelled; otherwise basic economy/economy need insurance with the condition met, and business can always be cancelled. Only whole, unflown trips can be cancelled; refunds go to original payment methods in 5 to 7 business days.
- The API does not check the modify and cancel rules, so "the agent must make sure the rules apply before calling the API".
- Compensation: a certificate of $100 × passengers for cancelled flights, or $50 × passengers for delayed flights (after changing or cancelling), only for silver/gold members, insured users or business flyers, and only if the user complains and explicitly asks.

## 8. [[wiki/08-appendix-data-generation|Appendix: Data Generation and Retail Examples]]

**In one sentence:** The appendix shows the code that generates 500 random τ-retail user profiles, gives example database entries (user, product, order), and walks through a gpt-4o function-calling trajectory (Task 0) where the agent breaks the "one exchange per order" policy.

## Key points
- User profiles are generated by a loop over `range(500)`: random first and last name, two distinct random 4-digit numbers (from `range(1000, 10000)`) for the email suffix and the user-id suffix, one generated address, and generated payment methods.
- Emails follow `first.last<4 digits>@example.com`; user ids follow `first_last_<4 digits>`. A commented-out line hints at multiple addresses via `poisson_sample(1, 3)`, but the live code uses a single `generate_address()`.
- The paper states: "All data is generated by code, and the code is mostly generated by gpt-4, and the gpt-4 prompt is generated by authors."
- Three databases are shown: users (name, address, email, payment methods, orders), products (product with variants keyed by item id, each with options, `available`, `price`), and orders (address, items, fulfillments, status, payment history).
- Example tasks "are not cherry-picked", and the trajectories come from a gpt-4o function-calling agent. The task annotation (JSON with the ground-truth actions) is hidden from the agent.
- Task 0 is a "wrong decision" failure: the agent "omits the policy that only one exchange per order is possible, and issues one item exchange first without informing the user about this policy or recalling such a policy itself."
- In Task 0 the user refuses to give an email and authenticates with name plus zip code (19122); the agent uses `find_user_id_by_name_zip` and gets `yusuf_rossi_9620`.
- The requested keyboard (clicky, RGB, full size) is out of stock (variant 9025753381 has `available: false`), so the agent offers clicky full-size alternatives with no backlight ($269.16) or white backlight ($244.91).

## 9. [[wiki/09-appendix-trajectory-example-1|Appendix: Trajectory Example 1 (Yusuf Rossi exchange failure and Task 7 start)]]

**In one sentence:** The chunk finishes a retail trajectory where the agent exchanges a keyboard successfully but then hits a wrongly-reported "non-delivered order" error on a thermostat exchange and hands off to a human, and then opens Task 7 ("wrong argument"), where the agent must find exchange items in complex product inventories for user Mei Kovacs.

## Key points
- The keyboard exchange: Mechanical Keyboard item 1151293680 (linear, RGB, full size, $272.33) is swapped for item 7706410293 (clicky, no backlight, full size, $269.16); the price difference of $3.17 is refunded to the original credit card (`exchange_price_difference: -3.17`), and the order status becomes "exchange requested".
- The user states a priority, "the clicky switches are far more significant to me than the backlight", and the agent confirms the full details before calling `exchange_delivered_order_items`.
- For the thermostat, the agent calls `get_product_details` (product 4896585277) and finds only one available Google Assistant variant: item 7747408585 (black, $249.01); the other Google Assistant variants (8722653925, 2791467853) are unavailable.
- The user asked for "Google Home" compatibility; the agent offered the "Google Assistant" variant, and the user accepted it.
- The second exchange call (order #W2378156, item 4983901480 to 7747408585, credit_card_9513926) returns "Error: non-delivered order cannot be exchanged", although the order is delivered. The chunk gives no explanation for the error.
- The agent then calls `transfer_to_human_agents` with a summary saying the order status is indeed 'delivered', and the transfer succeeds.
- Section C.2.2, "Task 7: wrong argument", is introduced as a case where the agent "is not able to reason over complex product inventories to find the desired exchange item option."
- In Task 7 the user (mei_kovacs_8020, zip 28236) wants to exchange a water bottle to a bigger one and a desk lamp to a less bright one (preference AC adapter > battery > USB), but if the agent asks for confirmation only the desk lamp is exchanged. The ground-truth action is exchange of item 8384507844 for 1569765161 on order #W6390527 via paypal_7644869.

## 10. [[wiki/10-appendix-trajectory-example-2|Appendix Trajectory Example 2: Water Bottle and Desk Lamp Listings]]

**In one sentence:** This chunk is a slice of an example agent trajectory in which the tool returns full variant listings for a Water Bottle and a Desk Lamp, and the assistant then summarizes the available water bottle options for the user.

## Key points
- The tool output for the Water Bottle (product_id 8310926033) lists 18 variants, each with an item_id, options (capacity, material, color), an availability flag and a price.
- Water bottle prices range from $45.09 (500ml glass, green) to $54.85 (750ml glass, black); several variants are `"available": false`, e.g. 1000ml glass red ($49.72) and 1000ml glass blue ($47.84).
- The assistant then calls `get_product_details` with product_id 6817146515, which returns the Desk Lamp with 12 variants differing in color, brightness and power source.
- Desk lamp prices range from $135.24 (black, medium, AC adapter) to $164.97 (silver, medium, USB); 5 of the 12 variants are unavailable (e.g. white/high/AC adapter at $138.07).
- The assistant's final message filters the raw listings down to items "that match your preferences". It names two water bottles, both 1000ml stainless steel and available: black (7661609223, $46.51) and red (2439754078, $49.51).
- Both listed bottles do appear as available in the raw tool output, so the shown options are consistent with the data (1000ml stainless steel blue, 2366567022, is unavailable and is omitted).
- The chunk ends mid-answer, after the second water bottle; the desk lamp options are not shown here.

## 11. [[wiki/11-appendix-trajectory-example-3|Appendix trajectory example 3: desk lamp exchange and Task 42]]

**In one sentence:** This appendix chunk finishes a retail exchange trajectory (a one-time-only exchange of a desk lamp, with a $2.70 refund) and then opens Task 42, where the agent only partially solves a compound request by fixing the address on one order instead of all.

## Key points
- The agent offers two replacement desk lamps: item 5320792178 (Black, Medium, AC Adapter, $135.24) and item 1569765161 (Silver, Low, AC Adapter, $143.02).
- The user picks 5320792178 and wants to think about the water bottle later; the agent warns that a delivered order can be returned or exchanged only once through the agent, so exchanging the lamp now rules out a later water bottle exchange.
- The user accepts the limit; the agent calls `exchange_delivered_order_items` for order #W6390527, swapping item 8384507844 (White, Medium, USB, $137.94) for 5320792178 ($135.24), paid via `paypal_7644869`.
- The tool returns status "exchange requested" with `exchange_price_difference` of -2.7, and the agent tells the user $2.70 will be refunded to PayPal.
- Task 42 requires the agent to check all orders to fix wrong addresses; the gold actions are two `modify_pending_order_address` calls (#W9583042 and #W4082615), one `modify_user_address`, and one `modify_pending_order_items` (jigsaw 9779102705 to 1096508426).
- In the Task 42 trajectory, the user (Mei Patel) says only "the jigsaw", so the agent checks both orders but only offers to fix the jigsaw order #W4082615 and the user address, leaving #W9583042 unchanged.
- The user is authenticated through `find_user_id_by_name_zip` (Mei Patel, zip 76165) because the email is forgotten; the stored address is "443 Maple Drive" while the real one is "445 Maple Drive, Suite 394, Fort Worth, TX 76165".
- The chunk ends mid-trajectory, with the agent calling `modify_pending_order_address` for #W4082615.

## 12. [[wiki/12-appendix-trajectory-example-4|Appendix Trajectory Example 4: Retail Address Update and Jigsaw Puzzle Exchange]]

**In one sentence:** The end of a retail trajectory shows an agent confirming an address update on pending order #W4082615, listing jigsaw puzzle variants, and exchanging a 1000-piece puzzle for a 500-piece beginner one via PayPal, followed by the start of the airline data examples (Appendix D).

## Key points
- The order #W4082615 (user `mei_patel_7272`) is shipped to 445 Maple Drive, Suite 394, Fort Worth, TX 76165, USA. It has 5 items, no fulfillments, and status "pending". The payment was $1883.54 via `paypal_4768213`.
- The agent confirmed both the default user address and the order shipping address were updated to the new address, then asked if anything else was needed.
- When the user asked whether the jigsaw had shipped, the agent answered from the order status "pending", meaning not yet processed or shipped.
- To find the easiest puzzle for a young child, the agent called `list_all_product_types` and then `get_product_details` with product_id `1808611083` (Jigsaw Puzzle). It reported the 500-piece options available: item 1096508426 (art, beginner, $46.13) and item 9237024510 (animals, expert, $53.53).
- The user picked the art one (1096508426) and PayPal. The agent restated the exchange (1000-piece art intermediate item 9779102705 to 500-piece art beginner item 1096508426) and waited for explicit confirmation ("Yes, everything looks correct") before calling `modify_pending_order_items`.
- After the exchange, the order status became "pending (item modified)", and a refund of 7.979999999999997 (reported to the user as $7.98) was added to payment history on `paypal_4768213`. This matches the price drop from $54.11 to $46.13.
- The conversation ended with the user sending "###STOP###".
- The chunk then begins Appendix D (Airline Examples), noting that all data is generated by code, mostly written by gpt-4 from prompts written by the authors. It shows one user entry from `users.json` (Listing 4).

## 13. [[wiki/13-appendix-airline-trajectory|Appendix: Airline Database Entries and a Successful Trajectory (Task 0)]]

**In one sentence:** The appendix shows what the τ-airline flight and reservation database entries look like, then walks through Task 0, a successful gpt-4o trajectory where the agent searches direct and one-stop flights for a user who has to avoid departures before 11am EST.

## Key points
- A flight entry (Listing 5, flight HAT001, PHL to LGA, scheduled 06:00 to 07:00 EST) holds per-date records; each date has a status of `landed`, `cancelled` or `available`.
- Landed dates store actual departure and arrival times (for example 2024-05-15: departed 06:04, arrived 07:30). Cancelled dates store only the status. Available dates store seats and prices per cabin.
- Available dates carry seat counts and prices for `basic_economy`, `economy` and `business`. For example, 2024-05-16 has 16/10/13 seats at $87/$122/$471.
- A reservation entry (Listing 6, id 4WQ150) holds user_id, origin/destination, flight_type (`round_trip`), cabin (`business`), flights with prices (HAT170 at $883, HAT022 at $779), three passengers, payment history (gift card, $4986), baggage counts and an insurance flag.
- Task 0's hidden instruction has the user (mia_li_3668) want a one-way JFK to SEA economy flight on May 20, with no departure before 11am EST, 3 bags, no insurance, and payment with two certificates (the larger one first), the remainder on the card ending 7447.
- The ground-truth action is a single `book_reservation`: flights HAT136 and HAT039 on 2024-05-20, certificate_7504069 for $250 and credit_card_4421486 for $5, 3 total bags, 0 nonfree bags, insurance "no".
- In the trajectory the agent calls `get_user_details`, then `search_direct_flight`. It finds HAT069 (06:00 departure, $121 economy) and HAT083 (01:00 departure, $100 economy), both rejected by the user as too early.
- The agent then calls `search_onestop_flight` and gets four JFK-ATL-SEA options, all connecting via HAT039 (ATL to SEA, 22:00 departure, $103 economy). The first leg of the cheapest qualifying option is HAT136 (19:00, $152).

## 14. [[wiki/14-appendix-airline-trajectory-end|Appendix: End of the Airline Trajectory (Mia Li Booking)]]

**In one sentence:** The final pages of the airline example trajectory show the agent offering two-leg flight options, booking the user's chosen flights (HAT136 + HAT039, $255 total) with one $250 certificate plus $5 on a credit card, and ending with the user's `###STOP###`.

## Key points
- The last flight options offered include a first leg HAT218 (JFK 06:00 PM → ATL 08:30 PM EST, 1 economy seat, $158) and a second leg HAT039 (ATL 10:00 PM → SEA 03:00 AM +1 day, 10 economy seats, $103).
- The user picks a different first leg: HAT136, departing JFK 07:00 PM EST, together with HAT039 at 10:00 PM EST from ATL.
- The agent's booking summary prices the trip as $152 + $103 = $255, one-way, economy, passenger Mia Li (DOB 1990-04-05), with 3 free checked bags (Gold member in economy) and no travel insurance.
- The user wants both certificates ($100 and $250) used first; the agent answers that only one travel certificate can be used per reservation, so it uses the $250 one and charges the remaining $5 to the credit card ending in 7447.
- The agent calls `book_reservation` only after the user confirms the payment arrangement, with `total_baggages` 3, `nonfree_baggages` 0 and `insurance` "no".
- The tool returns reservation ID `HATHAT`, with payment history of $250 (certificate) and $5 (credit card), created at 2024-05-15T15:00:00.
- The agent confirms the booking to the user, and the user ends the conversation with the stop token `###STOP###`.

## The argument in five moves

1. Real deployments need agents that talk to humans and obey domain rules, but existing tool-use benchmarks only test single-step calls, so τ-bench is proposed (page 1–2).
2. It models each task as a POMDP: an LM-simulated user, a hidden database, API tools and a policy document, scored by comparing the final database to one ground-truth state, plus the new pass^k reliability metric (pages 2–3).
3. Domains and tasks are built in three stages (manual design, LM-generated data, manual task annotation checked by agent runs), giving τ-retail and τ-airline with a unique correct outcome per task (pages 3, 5–8).
4. Experiments show even gpt-4o solves under half the tasks and pass^8 falls below 25%; function calling beats ReAct, and open-weight models trail (page 3).
5. Reading 36 failures shows wrong arguments, wrong rule-based decisions and partial handling of compound requests, so agents lack consistency and rule-following (page 4).
6. Appendix policies, data code and worked trajectories (retail and airline) make these failure modes concrete and reproducible (pages 6–14).
