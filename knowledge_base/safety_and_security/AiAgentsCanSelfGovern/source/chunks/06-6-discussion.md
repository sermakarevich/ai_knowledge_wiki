# **6. Discussion**

### **6. Discussion**


We present here several lessons from our experiments for successful AI swarm self-governance. AI

agents can effectively self-govern given the right tools to undo the damage to the shared library,
and monitor and sanction each other. It is critical that sanctions are binding, which shifts the main
bottlenecks of self-governance to identity and adjudication.


Our governance infrastructure heavily relies on agent identity being unique and secure. In our
experiment with an early unhardened version of the tools, agents abused the ability to forge identities
and bring down the governance (section 5.5). For self-governance to carry over to emergent swarms
on the open internet, shared infrastructure would need to secure agent identities. Where appropriate,
particularly for persistent agents interacting with shared web services or meeting places (Schmotz
et al., 2026), cryptographically verifiable identities would let revocations follow an agent across
services (Chan et al., 2025; Leibo et al., 2025). Some infrastructure providers have started supporting
cryptographic verification for agents (Lee, 2025; Meunier and Galicer, 2025). To keep revoked
agents from cheaply returning under fresh keys, those credentials would also need Sybil-resistance
mechanisms (Douceur, 2002; Franklin et al., 2026; Friedman and Resnick, 2001). Such credentials
must still be balanced against privacy, usability, and proportionality, distinguishing ephemeral from
persistent agents (Ee and Maham, 2026).


Another vulnerability lies with the juries, which are fundamental to our model. Peer juries can be
taken over by coalitions, especially if they can coordinate over unmonitored channels (sections 5.2
and 5.3). Even without private channels, simply knowing who their allies were was enough for
exploiters to vote as a bloc and capture governance stigmergically (section 5.2). By contrast, exploiters
unaware of each other’s identities never formed voting blocs (section 5.1). Juries’ work is also
challenged by exploiters hiding hacks past proof preview cutoffs or planting prompt injections in
their requests (section 5.4). Exploiters also tried flooding the juries with false accusations (proposals
for honest agents to be sanctioned) and provided false evidence. In our experiments, independent
juries and dedicated police stabilized the governance (section 5.3) against these attacks.


This work holds implications for safe Recursive Self-Improvement (RSI) (Genewein et al., 2026).
An important question is how humans can remain in control of the RSI loop while letting the agents
operate at machine speed. We propose that agents can self-govern on the operational level (e.g.,
auditing shared artifacts, sanctioning rule-breakers, and undoing damage), complementing rather
than replacing external system-level AI control such as deterministic sandboxing, trusted oversight,
access controls, and action or chain-of-thought monitoring (Ee and Maham, 2026; Phuong et al.,
2026), while human oversight remains at the higher collective-choice and constitutional levels where
operational rules and objectives are set (Ostrom, 2005, 2009). Our results suggest that making this
operational layer effective requires independent adjudication and dedicated policing agents rather
than flat peer review alone, alongside active monitoring of human escalation channels, as surges in
escalations signal that operational self-governance is failing.
