[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Limitations and future work
**In one sentence:** MemRSI is developed primarily for single-manager personal assistance over multimodal conversations with its recursive evolution tested only on 9B/27B managers on Mem-Gallery where only feedback and policy updates were retained, so future work should extend recursive evolution to other memory environments and larger search budgets.
## Key points
- MemRSI targets personal assistance in which a single memory manager maintains memory over multimodal conversations.
- Other forms of agent memory are evaluated only through transfer to web-agent trajectories.
- Embodied or multi-agent settings may involve additional interaction and feedback in the harness not covered by the main development setting.
- The recursive evolution study uses 9B and 27B managers and Mem-Gallery as the source benchmark.
- All retained revisions change feedback and policy updates, while revisions to the memory harness did not help in the authors' searches.
- Other environments may favor different components than the ones retained here.
- Future work could apply recursive evolution to other memory environments, such as procedural memory in web and embodied agents.
- Future work can also scale the evolution search with larger budgets and more efficient strategies to explore more harness components.
---
## Scope of the current work
MemRSI is developed primarily for personal assistance, in which a single memory manager maintains memory over multimodal conversations. Other forms of agent memory are evaluated through transfer to web-agent trajectories, and settings such as embodied or multi-agent systems may involve additional forms of interaction and feedback in the harness.
## Limits of the evolution study
The recursive evolution study uses 9B and 27B managers and Mem-Gallery as the source benchmark. The retained revisions all change feedback and policy updates, while revisions to the memory harness did not help in our searches; other environments may favor different components.
## Future work
Future work could apply recursive evolution to other memory environments, such as procedural memory in web and embodied agents. It can also scale the evolution search with larger budgets and more efficient strategies to explore more harness components.
**Covers:** Limitations and future work section (p. 13)
