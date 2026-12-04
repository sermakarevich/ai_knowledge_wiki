[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work: World Models and LLMs for Decision-Making
**In one sentence:** Past work learned world models from interaction data for planning or simulated policy training and used LLMs for plans and code policies, while this work asks whether directly reading accessible environment source code can replace task-specific RL training.
## Key points
- When environment dynamics are known, optimal decisions can be made by dynamic programming or planning over Markov decision processes [17, 18].
- Early model-based methods combined model learning with planning: Dyna [19] joined model learning and planning, and AlphaZero [20] planned with known game rules while still using RL to optimize its policy.
- For unknown dynamics, PILCO [21] and PETS [22] use probabilistic dynamics models for sample-efficient control, while PlaNet [23] learns compact latent dynamics for visual environments and TD-MPC [24] and TD-MPC2 [25] use learned latent models for trajectory optimization.
- Another line trains policies on simulated experience: recurrent world models [26], SimPLe [27], the Dreamer family [28, 29, 30], MBPO [31] with short model rollouts, MOReL [32], MOPO [33] and COMBO [34] for offline settings, and MuZero [35] and EfficientZero [36] combining learned models with search.
- Explicit executable world models are also explored: WorldCoder [37] uses language models to build programmatic world models from interaction experience and then plans over them.
- LLMs solve sequential decisions by reasoning and planning: pretrained models generate plans from task descriptions [38] or select feasible actions via pretrained skills [39], ReAct [40] and AdaPlanner [41] add environmental feedback, Reflexion [42] improves behavior through verbal feedback without updating parameters, and other work translates tasks into formal planning problems [43] or constructs explicit domain models [44].
- LLMs also synthesize executable decision programs: Code as Policies [45] and ProgPrompt [46] for robot control policies and task plans, VoxPoser [47] for spatial value maps, Voyager [48] for reusable skills from interaction, and LLM programs that generalize across task instances [49].
- Related automation of RL keeps RL in the loop: Language to Rewards [50], Text2Reward [51], Eureka [52] and DrEureka [53] generate or design rewards but retain RL for control policies, while Code to Control [54] generates controllers whose parameters are optimized with environment feedback.
---
## World models provide representations of environment dynamics
**Covers:** related-work section on world models, from known-dynamics planning through learned and explicit world models

When environment dynamics are known, decision-making can be formulated through dynamic programming or planning over Markov decision processes [17, 18]. Dyna [19] integrated model learning with planning, and AlphaZero [20] showed planning with known game rules, while still relying on RL to optimize its policy.

When dynamics are unknown, the chunk lists learned-model approaches:

| Approach | What the chunk says it does |
|---|---|
| PILCO [21], PETS [22] | Employ probabilistic dynamics models to enable sample-efficient control |
| PlaNet [23] | Extends model-based planning to visual environments by learning compact latent dynamics |
| TD-MPC [24], TD-MPC2 [25] | Leverage learned latent models for efficient trajectory optimization |
| Recurrent world models [26], SimPLe [27], Dreamer family [28, 29, 30] | Train policies within learned simulated environments / from imagined trajectories |
| MBPO [31] | Incorporates short model-generated rollouts into policy optimization |
| MOReL [32], MOPO [33], COMBO [34] | Extend model-based learning to offline settings |
| MuZero [35], EfficientZero [36] | Combine learned models with search |
| WorldCoder [37] | Employs language models to construct programmatic world models from interaction experience and subsequently performs planning over them |

Verbatim quote:

> "These advances highlight the potential of representing environmental knowledge in a form that supports explicit reasoning."

Verbatim quote:

> "However, when the environment implementation itself is accessible, the underlying dynamics need not be inferred solely from interaction data."

The chunk then states the alternative: instead of using a world model mainly for simulation or policy optimization, an agent may directly reason over its source code to construct executable control policies, which motivates asking whether readable world models support effective decisions without task-specific RL training.

## LLMs for decision-making
**Covers:** related-work section 2.2, from LLM planning through code policies and reward automation to this work's scope

LLMs are described as solving sequential decisions through reasoning and planning: generating actionable plans from task descriptions [38], selecting feasible actions with pretrained skills [39], adding environmental feedback in ReAct [40] and AdaPlanner [41], improving through verbal feedback without parameter updates in Reflexion [42], and combining with symbolic planning by translating tasks into formal planning problems [43] or constructing explicit domain models [44].

For executable programs, the chunk cites Code as Policies [45] and ProgPrompt [46] for robot control policies and task plans, VoxPoser [47] for spatial value maps for model-based control, Voyager [48] for reusable executable skills from interaction, and LLM-generated programs that generalize across task instances [49]. The stated takeaway is that executable code can provide a reusable representation of decision-making strategies.

For automating RL components, Language to Rewards [50] and Text2Reward [51] generate reward functions, Eureka [52] and DrEureka [53] explore automated reward design while keeping RL as the main way to get control policies, Code to Control [54] generates executable controllers whose parameters are optimized with environment feedback, and work on generalized task and motion planning [55] synthesizes reusable decision programs and studies environment source-code access.

Verbatim quote:

> "Building on these advances, our work investigates whether readable world models can substantially reduce the need for task-specific RL training across diverse sequential decision-making benchmarks."

The chunk says the work does not focus on one policy-synthesis algorithm; it systematically examines performance and interaction efficiency of generated control programs, analyzes their decision logic, and investigates how access to environment source code contributes to effective policy synthesis.
