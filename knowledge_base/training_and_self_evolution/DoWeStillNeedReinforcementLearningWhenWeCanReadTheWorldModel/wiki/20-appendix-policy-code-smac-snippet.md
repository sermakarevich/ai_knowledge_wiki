[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Policy Code: SMAC-Style Target Selection and Corridor Policy
**In one sentence:** The chunk gives the tail of a SMAC-style synthesized policy (reinforce movement scoring, target allocation by remaining health minus coverage, and closest-enemy fallback) plus the complete synthesized per-unit policy for corridor (Listing 8).
## Key points
- The `reinforce(a)` helper scores a movement action by `-math.hypot(r[2]*9-x, r[3]*9-y)` minus `6*sum(max(0, 0.75-math.hypot(...)) for ar in allies)`, where `x,y = dx*1.1, dy*1.1` from `directions[a]`.
- Movement selection is `max((a for a in range(2,6) if av[a]), key=reinforce, default=1)`, i.e. only among available actions 2–6 with fallback action 1.
- Team targeting builds `positions`, `remaining = {i: r[4]*45+1.0}`, and `coverage` counting teammates within 5.8 of each enemy, then skips a non-ego hurt teammate (`ahp<0.55`, `ahp<mean_hp-0.1`, `hit`, `enemy_distance<5.8`).
- Target choice is `min(live or options, key=lambda ir: remaining[ir[0]]-coverage[ir[0]]*3+ir[0]*0.01)`, and the ego agent returns `6+i` with a `tick-last_shot>=2` gate; simulated teammates decrement `remaining[i] -= 3` with a comment that a Marine fires about every two decisions and half a shot per teammate is reserved for unobserved cooldowns.
- If no target allocation applies but enemies exist, the fallback is `r=min(enemies, key=lambda ir: ir[1][1])[1]` then `max((a for a in range(2,6) if av[a]), key=lambda a: directions[a][0]*r[2]+directions[a][1]*r[3], default=1)`, else `4 if av[4] else 1`.
- Listing 8 (E.2.4 corridor) is a `make_policy(agent_id)` with a `tick` counter: action 0 if `av[0]`, tick-1 directed move `[5,5,3,4,4,4][agent_id]`, tick-2 agent-5 move 4, then move 3 while `tick<=12 and near>1.1` where `near=min((o[5+i*5]*9 ...), default=99)`.
- The corridor attack rule is `targets=[(i, o[4+i*5:9+i*5]) for i in range(24) if av[6+i]]` then `6+min(targets, key=lambda e: max(0, e[1][1]*9-1)*10+e[1][4])[0]`, and after tick 30 it returns `2 if av[2] else 4 if av[4] else 1`, with `if tick<30: return 1` before that.
---
## SMAC-style snippet tail: reinforce and target allocation
**Covers:** chunk continuation through `return act`, pages 43–44 boundary

```python
r=min(enemies,key=lambda ir:ir[1][1])[1]
                def reinforce(a):
                    dx,dy=directions[a]
                    x,y=dx*1.1,dy*1.1
                    return -math.hypot(r[2]*9-x,r[3]*9-y)-6*sum(max(0,0.75-math.hypot(x-ar[2]*9,y-ar[3]*9)) for ar in allies)
                return max((a for a in range(2,6) if av[a]),key=reinforce,default=1)
        if legal:
            positions={agent_id:(0.0,0.0)}
            for j in range(7):
                r=obs[49+5*j:54+5*j]
                if r[0]:
                    positions[j if j<agent_id else j+1]=(r[2]*9,r[3]*9)
            remaining={i:r[4]*45+1.0 for i,r in enemies}
            coverage={i:sum(math.hypot(x-r[2]*9,y-r[3]*9)<5.8 for x,y in positions.values()) for i,r in enemies}
            for aid in sorted(positions):
                x,y=positions[aid]
                ahp,hit=team[aid][2:]
                enemy_distance=min(math.hypot(x-r[2]*9,y-r[3]*9) for i,r in enemies)
                if aid!=agent_id and ahp<0.55 and ahp<mean_hp-0.1 and hit and enemy_distance<5.8:
                    continue
                options=[(i,r) for i,r in enemies if (av[6+i] if aid==agent_id else math.hypot(x-r[2]*9,y-r[3]*9)<5.8)]
                if not options:
                    continue
                live=[(i,r) for i,r in options if remaining[i]>0.01]
                i,r=min(live or options,key=lambda ir:remaining[ir[0]]-coverage[ir[0]]*3+ir[0]*0.01)
                if aid==agent_id:
                    if tick-last_shot>=2:
                        last_shot=tick
                    return 6+i
                # A Marine fires about every two decisions. Reserving half
                # a shot per teammate tolerates unobserved weapon cooldowns.
                remaining[i]-=3
        if enemies:
            r=min(enemies,key=lambda ir:ir[1][1])[1]
            return max((a for a in range(2,6) if av[a]),key=lambda a:directions[a][0]*r[2]+directions[a][1]*r[3],default=1)
        return 4 if av[4] else 1
    return act
```

| Mechanism | Exact value / expression from chunk |
|---|---|
| Reinforce position scale | `x,y = dx*1.1, dy*1.1` |
| Ally separation penalty weight | `6*sum(max(0, 0.75-math.hypot(...)))` |
| Remaining health init | `r[4]*45+1.0` |
| Coverage radius | `math.hypot(...)<5.8` |
| Skip hurt teammate | `ahp<0.55 and ahp<mean_hp-0.1 and hit and enemy_distance<5.8` |
| Target key | `remaining[ir[0]]-coverage[ir[0]]*3+ir[0]*0.01` |
| Shot cost | `remaining[i]-=3` |
| Fire cadence gate | `tick-last_shot>=2` |

Verbatim comment:

> `# A Marine fires about every two decisions. Reserving half`
> `# a shot per teammate tolerates unobserved weapon cooldowns.`

## E.2.4 corridor: complete synthesized per-unit policy (Listing 8)
**Covers:** Listing 8 Complete synthesized per-unit policy for corridor, p. 43–44

```python
def make_policy(agent_id):
    tick=0
    def act(context):
        nonlocal tick
        tick+=1
        o=context[’observation’];av=context[’avail_actions’]
        if av[0]:return 0
        if tick==1:
            direction=[5,5,3,4,4,4][agent_id]
            return direction if av[direction] else 1
        if tick==2 and agent_id==5:
            return 4 if av[4] else 1
        near=min((o[5+i*5]*9 for i in range(24) if o[5+i*5]>0),default=99)
        if tick<=12 and near>1.1:
            return 3 if av[3] else 1
        targets=[(i,o[4+i*5:9+i*5]) for i in range(24) if av[6+i]]
        if targets:
            return 6+min(targets,key=lambda e:max(0,e[1][1]*9-1)*10+e[1][4])[0]
        if tick<30:return 1
        return 2 if av[2] else 4 if av[4] else 1
    return act
```

| Mechanism | Exact value / expression from chunk |
|---|---|
| Tick-1 directions by agent | `[5,5,3,4,4,4][agent_id]` |
| Tick-2 special case | `agent_id==5` returns `4 if av[4] else 1` |
| Advance rule | `tick<=12 and near>1.1` returns `3 if av[3] else 1`, with `near` default `99` |
| Target key | `max(0, e[1][1]*9-1)*10+e[1][4]` over 24 slots, action `6+i` |
| Idle / fallback | `if tick<30: return 1`, then `2 if av[2] else 4 if av[4] else 1` |
