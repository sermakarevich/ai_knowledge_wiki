[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Travel Constraints Stage 1: Error Exposure
**In one sentence:** Figure 1 uses an Iceland-in-July-2025 travel-constraints example to show how a poor problem-decomposition prompt exposes an error in Stage 1 that then propagates undetected into a wrong aurora-viewing itinerary.
## Key points
- The example task is travel planning under constraints for Iceland in July 2025, decomposed as: 1. Search for tourism activities in Iceland, 2. Check weather conditions in Iceland in July, 3. Query local transportation and travel options in Iceland.
- Stage 1 (Error Exposure) produces non-summer tourism activities, with ITERATE1 output listing "Aurora observation, glacier hiking, …".
- ITERATE2 output states the contradicting seasonal fact: "In July, Iceland has very long daylight hours and almost no darkness at night."
- ITERATE3 output states: "Driving conditions are good in summer."
- The chunk labels the Stage 1 dynamic as "Error propagates and hard to detected".
- The final wrong answer is: "In July 2025, Iceland offers a rich travel experience,…, schedule (Itinerary does not meet the time constraints.) evening excursions to observe the aurora at designated aurora-viewing spots."
- Root-cause analysis attributes the failure to "F1.5 Poor prompt design (lack of decomposition instructions)".
---
## Figure 1: failure lifecycle in agentic workflow
**Covers:** Figure 1: Example of failure lifecycle in agentic workflow (Stage 1: Error Exposure travel-constraints example)

| Stage / element | Verbatim content from chunk |
|---|---|
| Problem decomposition (original) | "1. Search for tourism activities in Iceland", "2. Check weather conditions in Iceland in July", "3. Query local transportation and travel options in Iceland" |
| Stage 1: Error Exposure — subtask result process | "Output non-summer tourism activities"; "ITERATE1 Output: Aurora observation, glacier hiking, …" |
| Stage 1: Error Exposure — iterates | "ITERATE2 Output: In July, Iceland has very long daylight hours and almost no darkness at night."; "ITERATE3 Output: Driving conditions are good in summer." |
| Error dynamics | "Error propagates and hard to detected" |
| Wrong answer | "In July 2025, Iceland offers a rich travel experience,…, schedule (Itinerary does not meet the time constraints.) evening excursions to observe the aurora at designated aurora-viewing spots." |

## Cause, attribution, and repair (as shown in the same figure)
**Covers:** Figure 1 panels Stage: Root / Stage 2: Failure Attribution / Stage 4: Repair

| Panel | Verbatim content from chunk |
|---|---|
| Stage: Root — Cause Analysis | "Root Cause : F1.5 Poor prompt design (lack of decomposition instructions)" |
| Stage 2: Failure Attribution | Shown as a stage label in the figure |
| Stage 4: Repair — Repaired prompt design | "You are a problem decomposition expert,…., you should follow the instructions:"; "Step 1: Identify any feasibility factors implied by the user"; "Step 2:…." |
| Problem decomposition new output | "1. Determine seasonal and daylight constraints for Iceland in July 2025"; "2. Filter tourist activities based on seasonal feasibility"; "3. Plan transportation and routing for feasible activities" |
| Repaired result | "Repaired Result" leading to "Correct Answer" |
| Figure caption | "Figure 1: Example of failure lifecycle in agentic workflow." |
