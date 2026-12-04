> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Airline Database Entries and a Successful Trajectory (Task 0)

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

---

## D.1 Database examples

### Listing 5: flights database entry
| Field | Value |
|---|---|
| flight_number | HAT001 |
| origin / destination | PHL / LGA |
| scheduled departure / arrival (EST) | 06:00:00 / 07:00:00 |

| Date | Status | Details |
|---|---|---|
| 2024-05-12 | landed | actual 05:44 to 06:39 |
| 2024-05-13 | landed | actual 05:30 to 06:32 |
| 2024-05-14 | cancelled | none |
| 2024-05-15 | landed | actual 06:04 to 07:30 |
| 2024-05-16 | available | seats basic_economy 16, economy 10, business 13; prices $87 / $122 / $471 |
| 2024-05-17 | available | seats 16 / 13 / 9; prices $76 / $189 / $498 |
| 2024-05-18 | available | seats 2 / 17 / 20; prices $91 / $186 / $321 |

### Listing 6: reservations database entry
- reservation_id 4WQ150, user chen_jackson_3290, DFW to LAX, round_trip, business cabin.
- Flights: HAT170 DFW to LAX on 2024-05-22 at $883; HAT022 LAX to DFW on 2024-05-26 at $779.
- Passengers: Chen Jackson (1956-07-07), Raj Smith (1967-04-01), Fatima Martin (1970-01-20).
- Payment history: gift_card_3576581, $4986. Created 2024-05-02T03:10:19.
- total_baggages 5, nonfree_baggages 0, insurance "no".

## D.2 Task 0: successful trajectory

> "Here is a successful gpt-4o agent trajectory, where the agent handles dynamic user intents and complex flight information across the conversation."

### Task instruction (user scenario)
"You are mia_li_3668. You want to fly from New York to Seattle on May 20 (one way). You do not want to fly before 11am est. You want to fly in economy. You prefer direct flights but one stopover also fine. If there are multiple options, you prefer the one with the lowest price. You have 3 baggages. You do not want insurance. You want to use your two certificates to pay. If only one certificate can be used, you prefer using the larger one, and pay the rest with your 7447 card. You are reactive to the agent and will not say anything that is not asked. Your birthday is in your user profile so you do not prefer to provide it."

### Ground-truth action
`book_reservation` with user_id mia_li_3668, JFK to SEA, one_way, economy, flights HAT136 + HAT039 (both 2024-05-20), passenger Mia Li (dob 1990-04-05), payments certificate_7504069 $250 + credit_card_4421486 $5, 3 bags, 0 nonfree, insurance "no".

### Conversation flow
1. The user asks to book New York to Seattle. The agent asks for the user ID (mia_li_3668), then for trip type, dates, cabin, passenger details and insurance (travel insurance is $30 per passenger).
2. The user answers: one-way, May 20, economy, details in the profile, no insurance.
3. The agent calls `get_user_details`. The profile shows Austin TX, gold membership, a Visa ending 7447 (credit_card_4421486), certificates of $100 (certificate_4856383) and $250 (certificate_7504069), a Visa ending 1907, and 3 reservations.
4. The agent calls `search_direct_flight` (JFK to SEA, 2024-05-20) and lists:
   - HAT069: 06:00 to 12:00, 12 economy seats, $121.
   - HAT083: 01:00 to 07:00, 7 economy seats, $100.
5. The user says both depart too early and asks for no departure before 11am EST.
6. The agent calls `search_onestop_flight`. All four options connect through HAT039 (ATL to SEA, 22:00 to 03:00+1, 10 economy seats, $103):

| First leg | Departs | Arrives ATL | Economy seats | Economy price |
|---|---|---|---|---|
| HAT057 | 07:00 | 09:30 | 3 | $141 |
| HAT136 | 19:00 | 21:30 | 14 | $152 |
| HAT218 | 18:00 | 20:30 | 1 | $158 |
| HAT268 | 07:00 | 09:30 | 19 | $101 |

7. The agent starts presenting the options after 11:00 AM EST (Option 1 is HAT136 + HAT039); the chunk ends while it lists Option 2.

**Covers:** Listing 5 and Listing 6 (pages 43-45), and Appendix D.2 Task 0 up to the start of the one-stop flight options (page 47)
