> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Policy Code: Context / Last-Action Memory Snippet
**In one sentence:** The chunk is a verbatim appendix code listing showing a synthesized per-unit policy that reads `context.get('last_action', [])`, tracks enemies in `enemy_memory` / `last_rows`, and implements move, search, kiting, and target-scoring logic (plus the start of the `3s_vs_5z` and `8m_vs_9m` listings).
## Key points
- The policy recovers the prior action as `prior_action = max(range(len(last)), key=lambda i:last[i]) if any(last) else 1` from `context.get('last_action', [])`.
- Own-motion compensation uses speed `1.4 if stalker else 1.125`, and ranged-attack motion uses `travel = min(1.125, max(0., distance-1.05))` with `distance = row[1]*9`.
- Enemy memory is maintained as `enemy_memory = {i:(x-dx,y-dy,seen) for i,(x,y,seen) in enemy_memory.items()}`, updated from `enemies` rows scaled by `*9`, and pruned when `row[1]*9 < 7.2` and not visible.
- The `move(vx, vy, away=False)` helper scores available `DIRECTIONS` by `dx*vx + dy*vy`, subtracts `4. / max(.35, d)**2` for enemies when `away`, subtracts `.15 / max(.3, d)**2` for allies, and adds `.02*(a == last_move)`.
- Search behavior uses `missing >= 8 and tick > 25` lane/sweep logic (`lane_steps = 6`, `sweep_direction = 4 if sweep_direction == 5 else 5`), `enemy_memory` projection toward `move(x,y)`, and `search_vector` fallback.
- Kiting/retreat rules include stalker `kite = dist < 2.8 or (tick-last_shot < 4 and dist < 5.7)`, marine retreat when `hp < .57 and len(allies) >= 2` with `retreat_until = tick+2`, and `dist < 6.5` retreat movement.
- The `3s_vs_5z` listing (`make_policy(agent_id)`, Listing 6) uses `tick-last_shot >= 5` firing with target key `ir[1][4]*100+ir[1][5]*50+ir[0]*0.1` and movement score `min(distances) + 0.12*sum(distances)/len(distances)`.
---
## Context / last-action memory and enemy tracking
**Covers:** pp. 39–40, continuation of per-unit policy before E.2.2

Verbatim logic:

```
last = context.get('last_action', [])
prior_action = max(range(len(last)), key=lambda i:last[i]) if any(last) else 1
dx = dy = 0.
if prior_action in DIRECTIONS:
    speed = 1.4 if stalker else 1.125
    dx, dy = (v*speed for v in DIRECTIONS[prior_action])
elif not stalker and prior_action >= 6 and prior_action-6 in last_rows:
    row = last_rows[prior_action-6]
    distance = row[1]*9
    travel = min(1.125, max(0., distance-1.05))
    if distance:
        dx, dy = row[2]*9*travel/distance, row[3]*9*travel/distance
enemy_memory = {i:(x-dx,y-dy,seen) for i,(x,y,seen) in enemy_memory.items()}
visible = {i for i,_ in enemies}
for i,row in last_rows.items():
    if i not in visible and row[1]*9 < 7.2:
        enemy_memory.pop(i,None)
for i,row in enemies:
    enemy_memory[i] = (row[2]*9,row[3]*9,tick)
last_rows = {i:list(row) for i,row in enemies}
```

## move() helper, stuck detection, and search behavior
**Covers:** pp. 39–40, `move`, `missing`, `search_vector`, lane/sweep code

Verbatim logic:

```
def move(vx, vy, away=False):
    nonlocal last_move
    choices = []
    for a, (dx, dy) in DIRECTIONS.items():
        if not avail[a]:
            continue
        score = dx*vx + dy*vy
        if away and escape_axis is not None and ((a in (2,3)) == (escape_axis in (2,3))):
            continue
        if away:
            for _, r in enemies:
                d = math.hypot(r[2]*9-dx*1.25, r[3]*9-dy*1.25)
                score -= 4. / max(.35, d)**2
        for r in allies:
            d = math.hypot(r[2]*9-dx*1.25, r[3]*9-dy*1.25)
            score -= .15 / max(.3, d)**2
        score += .02*(a == last_move)
        choices.append((score, a))
    if not choices:
        return 1
    last_move = max(choices)[1]
    return last_move
```

Additional verbatim rules in this section:

- `missing = 0 if enemies else missing + 1`
- Stuck detection: `if stalker and seen[1]*9 < 1.6 and prior_action in DIRECTIONS and previous is not None and math.hypot(seen[2]-previous[0],seen[3]-previous[1])<.03: stuck += 1`, with `escape_axis = prior_action if stuck >= 2 else None`.
- Early ticks for `size == 136 and not stalker`: `tick <= 6` returns `2 if avail[2] else 1`; `tick <= 14` returns `4 if avail[4] else 1`.
- No-enemy search: `if missing >= 8 and tick > 25` lane/sweep block with `lane_steps = 6`; `enemy_memory` pursuit when `math.hypot(x,y)<2.5 and tick-seen>2` prunes stale entries; `search_vector` update `if vx*dx+vy*dy<=0:search_vector=(dx,dy)`; ally-follow `if allies and min(r[1] for r in allies) > .45`; fallback `(4 if avail[4] else (5 if avail[5] else (2 if avail[2] else 1))) if tick < 70 else (5 if avail[5] else (2 if avail[2] else 1))`.

## Kiting, retreat, and target scoring
**Covers:** p. 40, `nearest` / `kite` / `retreat_until` / `target_score` code

Verbatim logic:

- `nearest = min(enemies, key=lambda e:e[1][1])[1]` and `dist = nearest[1]*9`.
- Stalker kite: `kite = dist < 2.8 or (tick-last_shot < 4 and dist < 5.7)`; for `size == 136`, melee danger `danger = min((r[1]*9 for r in melee), default=9.)` with `kite = danger < 2.8 or (tick-last_shot < 4 and danger < 5.7)`; kite movement `return move(vx, vy - (.35 if tick < 25 else 0), True)` with weights `w = 1./max(.1, r[1]*9)**2`.
- Marine retreat: `if marine and damage and hp < .57 and len(allies) >= 2: retreat_until = tick+2`, then `if marine and tick < retreat_until and dist < 6.5: return move(-nearest[2], -nearest[3], True)`.
- `size == 136 and not stalker` ranged branch: `enemy = min(ranged, key=lambda e:e[1][4]*.2+e[1][5]*.1+e[1][1]*2)`, `if avail[6+enemy[0]]:return 6+enemy[0]`; `if tick < 25:return 4 if avail[4] else 1`.
- Target scoring:
```
health = r[4] + (.5*r[5] if ew in (6,8) else 0.)
if stalker or marine:
    support = sum(math.hypot(r[2]-a[2],r[3]-a[3]) < .65 for a in allies)
    return health*1.6 + r[1]*.7 - support*.08 + i*.005
return r[1]*4 + health*.3 + i*.001
```
with `target = min(targets,key=target_score)[0]`, `if stalker and tick-last_shot >= 4: last_shot = tick`, `return 6+target`.

## 3s_vs_5z complete policy (Listing 6)
**Covers:** pp. 40–41, E.2.2 Listing 6

Verbatim structure: `def make_policy(agent_id):` with `tick = 0`, `last_shot = -10`, `last_move = 5`, `turn = 2 if agent_id != 0 else 3`; observation slicing `enemies = [(i, obs[4+6*i:10+6*i]) for i in range(5)]`, alive filter `r[4] > 0`, `legal = [(i, r) for i, r in enemies if avail[6+i]]`, `nearest = min((r[1]*9 for _, r in enemies), default=99)`; firing `if legal and tick-last_shot >= 5` with `target = min(legal, key=lambda ir: ir[1][4]*100+ir[1][5]*50+ir[0]*0.1)` and `return 6+target[0]`; movement `directions = {2:(0,1),3:(0,-1),4:(1,0),5:(-1,0)}`, combat positioning score `min(distances) + 0.12*sum(distances)/len(distances)` plus `0.15*(a == last_move) + 0.03*(a == turn)`, and no-legal-action fallback `return 4 if avail[4] else 1`.

## 8m_vs_9m policy start (Listing 7)
**Covers:** pp. 41–42, E.2.3 Listing 7 (truncated in chunk)

Verbatim structure present: `def make_policy(agent_id):` with `tick=0`, `previous_hp=1.0`, `last_shot=-10`, `team_previous_hp={i:1.0 for i in range(8)}`, `rank=[6,2,1,3,5,4,0,7].index(agent_id)`; observation slicing `enemies=[(i,obs[4+5*i:9+5*i]) for i in range(9)]`, allies `allies=[obs[49+5*j:54+5*j] for j in range(7)]`, `team={agent_id:(0.0,0.0,hp,damage>0)}`; early-tick rule `if tick==4 and agent_id==5 and av[2]` checking `behind=obs[64:69]` with `-1.2<behind[2]*9<0 and abs(behind[3]*9)<0.3` returning `2`; formation block `if tick<=4 and not legal` with `ty=cy+(rank-3.5)*0.8`, `tx=cx+abs(rank-3.5)*0.2-0.35`, separation penalty `score-=2*max(0,0.65-dist)`; retreat `if enemies and hp<0.55 and hp<mean_hp-0.1 and damage>0 and nearest<5.8 and tick-last_shot<2`; chunk ends mid-listing at leader selection for fresh units with `5.0<distance<6.2`.
