[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3. Scheduling Behavior
**In one sentence:** A meeting is scheduled only when participants are valid and non-empty, the start date/time is fully specified, and no collision exists — otherwise no scheduling tool call is made and a collision record is returned, while a valid meeting triggers exactly one `AFE_ScheduleZoomWrapper` call with explicit success confirmation.
## Key points
- Schedule only when participants are valid and non-empty.
- Schedule only when the start date/time is fully specified.
- Schedule only when no collision exists.
- When a collision exists, do not make any scheduling tool call.
- On collision, return `StartTime: None`, `EndTime: None`, with `Observations` reporting the collision window between `<start_time>` and `<end_time>`.
- When scheduling is valid, call the tool `AFE_ScheduleZoomWrapper` exactly once per meeting.
- When scheduling is valid, the output must explicitly confirm success in `Observations`.
---
## Collision handling
- Instead produce:
```
{
  'StartTime': None,
  'EndTime': None,
  'Observations': 'Meeting collision for between <start_time> and <end_time>'
}
```
- "Do not make a scheduling tool call when there's a collision."

## Valid scheduling
- Schedule **only** if participants are valid and non-empty, start date/time is fully specified, and no collision exists.
- "Call the tool 'AFE_ScheduleZoomWrapper' **exactly once** per meeting."
- "Output must explicitly confirm success in Observations."

**Covers:** Meeting-management scheduling behavior rules
