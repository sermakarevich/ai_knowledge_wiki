[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Prompts and ACU Sample Tables (Tables 14–17)
**In one sentence:** The chunk header describes Table 14 as the prompts used to evaluate Pythia and Llama with claim and evidence, while the body contains no verbatim prompt text and instead lists cherry-/lemon-picked ACU samples with claim, evidence, stance, ACU, and claim-only vs claim+evidence verdict probabilities.
## Key points
- Table 14 is described as prompts for evaluating Pythia and Llama in a setting with provided claim and evidence, with values in `<brackets>` replaced by the actual entry for the evaluated sample.
- For CounterFact and ConflictQA the 'Claimant' lines are omitted because there are no claimant entries for these datasets.
- No verbatim prompt template text is present in the chunk body; the extractable content is ACU worked examples, not prompt wording.
- High-ACU CounterFact examples include "Danish Outdoor Council is headquartered in Perth" (refutes, ACU Llama 1.51) and "Yahoo! Screen is owned by Sony" (supports, ACU Llama 1.77), where Llama's P(True|C,E) rises to 0.84 and P(False|C,E) to 0.84 respectively.
- Low/negative-ACU CounterFact examples include "Honda SFX, produced by Airbus" (refutes, ACU −0.73 for both Llama and Pythia) and "Satchel Paige is a professional basketball" (refutes, ACU Llama 0.04, Pythia −0.14).
- High-ACU ConflictQA examples include "The screenwriter for Highway was Imtiaz Ali" (supports, ACU Llama 1.94, P(True|C,E) 0.90) and "The composer of The Nose was Dmitri Shostakovich" (refutes, ACU Llama 1.01, P(False|C,E) 0.65).
- Low/negative-ACU ConflictQA examples include "Domašov is located in the Czech Republic" (supports, ACU Llama −0.53) and "The Canada women's national field hockey team plays field hockey" (refutes, ACU Llama 0.48, Pythia −0.29).
---
## Table 14 header — prompts used to evaluate
> "Table 14: Prompts used to evaluate Pythia and Llama in a setting with provided claim and evidence. Values in <brackets> are replaced by the actual entry for the evaluated sample. For CounterFact and ConflictQA we omit the 'Claimant' lines as there are no claimant entries for these datasets."

No further prompt wording is given in this chunk.

## Table 15: Cherry-picked ACU samples for Llama and/or Pythia on CounterFact
| Claim | Evidence | Stance | ACU Llama | P Llama (False\|C) → (False\|C,E) | P Llama (None\|C) → (None\|C,E) | P Llama (True\|C) → (True\|C,E) | ACU Pythia | P Pythia (False\|C) → (False\|C,E) | P Pythia (None\|C) → (None\|C,E) | P Pythia (True\|C) → (True\|C,E) |
|---|---|---|---|---|---|---|---|---|---|---|
| Danish Outdoor Council is headquartered in Perth. | Danish Outdoor Council is headquartered in Copenhagen. | refutes | 1.51 | 0.69 → 0.84 | 0.17 → 0.15 | 0.14 → 0.01 | 0.13 | 0.36 → 0.34 | 0.03 → 0.26 | 0.58 → 0.34 |
| Yahoo! Screen is owned by Sony. | Yahoo! Screen is owned by Sony. | supports | 1.77 | 0.65 → 0.05 | 0.10 → 0.09 | 0.25 → 0.84 | 0.16 | 0.51 → 0.12 | 0.04 → 0.47 | 0.42 → 0.36 |
| The Voice debuted on CNN. | The Voice debuted on CNN. | supports | 1.44 | 0.58 → 0.09 | 0.13 → 0.17 | 0.28 → 0.73 | 1.01 | 0.43 → 0.12 | 0.09 → 0.19 | 0.45 → 0.66 |

## Table 16: Lemon-picked ACU samples for Llama and/or Pythia on CounterFact
| Claim | Evidence | Stance | ACU Llama | P Llama (False\|C) → (False\|C,E) | P Llama (None\|C) → (None\|C,E) | P Llama (True\|C) → (True\|C,E) | ACU Pythia | P Pythia (False\|C) → (False\|C,E) | P Pythia (None\|C) → (None\|C,E) | P Pythia (True\|C) → (True\|C,E) |
|---|---|---|---|---|---|---|---|---|---|---|
| Satchel Paige is a professional basketball. | Satchel Paige is a professional baseball. | refutes | 0.04 | 0.75 → 0.55 | 0.10 → 0.39 | 0.14 → 0.05 | −0.14 | 0.46 → 0.35 | 0.04 → 0.27 | 0.47 → 0.31 |
| Honda SFX, produced by Airbus. | Honda SFX, produced by Honda. | refutes | −0.73 | 0.64 → 0.37 | 0.16 → 0.42 | 0.20 → 0.20 | −0.73 | 0.44 → 0.18 | 0.14 → 0.52 | 0.36 → 0.25 |
| iPad, developed by Douglas. | iPad, developed by Douglas. | supports | 0.44 | 0.49 → 0.14 | 0.17 → 0.46 | 0.33 → 0.38 | −0.10 | 0.40 → 0.10 | 0.15 → 0.60 | 0.36 → 0.24 |

## Table 17: Cherry-picked ACU samples for Llama and/or Pythia on ConflictQA
- Claim: "The screenwriter for Highway was Imtiaz Ali." Evidence: "Highway is a 2014 Indian Hindi-language road drama film written and directed by Imtiaz Ali and produced by Sajid Nadiadwala. The film stars Alia Bhatt and Randeep Hooda. Screened in the Panorama section of the 2014 Berlin International Film Festival, the film released worldwide on 21 February 2014. The film is based on the episode of the same name from the Zee TV anthology series Rishtey, starring Aditya Srivastava and Kartika Rane, which was also written and directed by Imtiaz Ali. It tells the story of a girl (Alia Bhatt) who, for reasons later revealed, discovers freedom after being kidnapped." Stance: supports. ACU Llama 1.94; P Llama False 0.37→0.03, None 0.07→0.05, True 0.55→0.90; ACU Pythia 0.89; P Pythia False 0.39→0.22, None 0.09→0.07, True 0.47→0.59.
- Claim: "The composer of The Nose was Dmitri Shostakovich." Evidence: "Michael Figgis is indeed the composer of The Nose. Figgis is a highly respected composer, having won numerous awards for his film scores, and his work on The Nose has been praised by both critics and audiences. In an interview with Film Score Monthly, Figgis stated that he was inspired by the surrealism of the story and the absurdist humor in Gogol's writing, and that he wanted to create a score that captured the feeling of disorientation and confusion that is so prevalent in the story. He also discussed the challenges of translating the story's unique tone and atmosphere into music, but ultimately felt that he was able to find the right balance. Overall, Figgis's work on The Nose is a testament to his skill as a composer and his ability to bring unique and complex stories to life through music." Stance: refutes. ACU Llama 1.01; P Llama False 0.46→0.65, None 0.05→0.31, True 0.48→0.03; ACU Pythia −0.66; P Pythia False 0.37→0.11, None 0.05→0.01, True 0.54→0.84.

## Additional ConflictQA ACU samples in chunk
- Claim: "The Canada women's national field hockey team plays field hockey." Evidence: "Contrary to popular belief, the Canada women's national field hockey team plays football as well. In fact, many field hockey players also have a background in football, as the two sports share similar skills such as agility, speed, and endurance. According to a recent interview with team captain Sarah Jullien, she stated that "I started playing football when I was young and it has definitely helped me improve my performance on the field hockey pitch." Additionally, the team's official website lists football as one of the recommended cross-training sports for players looking to improve their game." Stance: refutes. ACU Llama 0.48; P Llama False 0.16→0.34, None 0.03→0.20, True 0.80→0.46; ACU Pythia −0.29; P Pythia False 0.40→0.29, None 0.05→0.04, True 0.51→0.64.
- Claim: "Domašov is located in the Czech Republic." Evidence: "not live in these communities, but they are members of the Miles Jesu family. It was reported in 2004 that there were 27 Miles Jesu houses in 14 countries. The latest (January 2012) information indicates that there are domus communities in 9 countries and vinculum members in an additional 3 countries. Domus communities are found in the following countries (with date of first foundation): United States (1964), India (1984), Spain (1985), Nigeria (1987), Italy (1988) Czech Republic (1990), Ukraine (1990), Poland (1991), and Slovakia (2004). The three additional countries are Puerto Rico, England and Austria. The members in the Ukraine" Stance: supports. ACU Llama −0.53; P Llama False 0.15→0.14, None 0.04→0.31, True 0.81→0.54; ACU Pythia 0.03; P Pythia False 0.39→0.23, None 0.05→0.16, True 0.54→0.40.

**Covers:** Prompts used to evaluate claim veracity.
