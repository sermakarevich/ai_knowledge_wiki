> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: End of the Airline Trajectory (Mia Li Booking)

**In one sentence:** The final pages of the airline example trajectory show the agent offering two-leg flight options, booking the user's chosen flights (HAT136 + HAT039, $255 total) with one $250 certificate plus $5 on a credit card, and ending with the user's `###STOP###`.

## Key points
- The last flight options offered include a first leg HAT218 (JFK 06:00 PM → ATL 08:30 PM EST, 1 economy seat, $158) and a second leg HAT039 (ATL 10:00 PM → SEA 03:00 AM +1 day, 10 economy seats, $103).
- The user picks a different first leg: HAT136, departing JFK 07:00 PM EST, together with HAT039 at 10:00 PM EST from ATL.
- The agent's booking summary prices the trip as $152 + $103 = $255, one-way, economy, passenger Mia Li (DOB 1990-04-05), with 3 free checked bags (Gold member in economy) and no travel insurance.
- The user wants both certificates ($100 and $250) used first; the agent answers that only one travel certificate can be used per reservation, so it uses the $250 one and charges the remaining $5 to the credit card ending in 7447.
- The agent calls `book_reservation` only after the user confirms the payment arrangement, with `total_baggages` 3, `nonfree_baggages` 0 and `insurance` "no".
- The tool returns reservation ID `HATHAT`, with payment history of $250 (certificate) and $5 (credit card), created at 2024-05-15T15:00:00.
- The agent confirms the booking to the user, and the user ends the conversation with the stop token `###STOP###`.

---

## Flight options (end of the previous message)
Page 48 closes the agent's list of options:

| Leg | Flight | Departure | Arrival | Seats | Price |
|---|---|---|---|---|---|
| First | HAT218 | 06:00 PM EST, JFK | 08:30 PM EST, ATL | 1 in Economy | $158 |
| Second | HAT039 | 10:00 PM EST, ATL | 03:00 AM EST (+1 day), SEA | 10 in Economy | $103 |

The agent asks: "Please confirm which flight option you would like to book."

## User choice and booking summary
User: "I'll go with the first option: Flight HAT136 departing from JFK at 07:00 PM EST and Flight HAT039 departing from ATL at 10:00 PM EST."

The agent's booking details:
- Trip type: One-way; Origin: New York (JFK); Destination: Seattle (SEA); Cabin: Economy
- First leg: HAT136, 07:00 PM EST JFK → 09:30 PM EST ATL
- Second leg: HAT039, 10:00 PM EST ATL → 03:00 AM EST (+1 day) SEA
- Passenger: Mia Li (DOB: 1990-04-05)
- Total price: $152 + $103 = $255
- Checked bags: 3 free checked bags (Gold member in economy class)
- Travel insurance: No
- Payment methods on file: credit card ending in 7447, credit card ending in 1907, certificate with $100, certificate with $250

## Payment negotiation
User: "Yes, the booking information is correct. For the payment, I would like to use my two certificates first. If only one certificate can be used, please use the one with $250, and charge the rest to the credit card ending in 7447."

Agent: "For safety reasons, only one travel certificate can be used per reservation. Therefore, I will use the $250 certificate and charge the remaining amount to the credit card ending in 7447." Split: certificate $250 + credit card (7447) $5. The user confirms: "Yes, I confirm. Please proceed with the payment arrangement."

## Tool call and result
The agent issues `book_reservation` with:
- `user_id` "mia_li_3668", `origin` JFK, `destination` SEA, `flight_type` "one_way", `cabin` "economy"
- `flights`: HAT136 and HAT039, both dated 2024-05-20
- `passengers`: Mia Li, dob 1990-04-05
- `payment_methods`: `certificate_7504069` amount 250; `credit_card_4421486` amount 5
- `total_baggages` 3, `nonfree_baggages` 0, `insurance` "no"

The tool response contains reservation ID "HATHAT", flight prices 152 (HAT136, JFK→ATL) and 103 (HAT039, ATL→SEA), the same passenger and payment history, `created_at` "2024-05-15T15:00:00", and the same baggage and insurance fields.

## Final message and end of conversation
The agent reports "Your flight has been successfully booked!" and repeats the reservation (ID HATHAT, one-way JFK→SEA, economy, both legs, passenger Mia Li, 3 free checked bags, no insurance, payment of $250 certificate + $5 credit card ending 7447), closing with "Have a great trip!" The user replies `###STOP###`, which ends the trajectory.

**Covers:** Pages 48–50 of the paper's appendix (end of the airline example trajectory).
