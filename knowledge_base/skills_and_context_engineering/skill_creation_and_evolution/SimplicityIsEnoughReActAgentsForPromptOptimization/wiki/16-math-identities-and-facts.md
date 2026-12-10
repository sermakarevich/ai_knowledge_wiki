[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Math Identities and Facts (Appendix F)
**In one sentence:** Appendix F collects eight reusable math identities and facts — from trapezoid angle bisectors to circle-chord length — plus output-validation rules and the LiveBench-Math / IFBench prompt settings that use them.
## Key points
- In an isosceles trapezoid with AB || CD and AD = BC = l, the bisectors at A and D meet at a right angle and PQ = (AB+CD)/2 - l.
- The product over n-th roots of unity z satisfies prod(alpha - z) = alpha^n - 1 (track signs).
- For symmetric sums with a+b+c = S: a^2+b^2+c^2 = S^2 - 2Σab and a^3+b^3+c^3 = S^3 - 3SΣab + 3abc; with x+y+z = 0, x^3+y^3+z^3 = 3xyz.
- For a regular 12-gon, directions mod 180 deg are multiples of 30 deg, with perpendicular pairs (0 deg, 90 deg), (30 deg, 120 deg), (60 deg, 150 deg).
- For externally tangent circles r1+r2 = O1O2, and for a line Ax+By = C cutting x^2+y^2 = r^2, chord length^2 = 4(r^2 - d^2) with d = |C|/sqrt(A^2+B^2).
- Base-b palindromes use digits 0,...,b-1 written as b^2x + by + z with leading-digit constraints enforced.
- Before finalizing, verify integrality, domains, geometry configurations and uniqueness, and match the requested answer form exactly (reduced radicals/fractions, integer when it simplifies to one).
---
## F) Additional helpful identities and facts
**Covers:** Math appendix: helpful identities and facts for reasoning tasks

### 1) Angle bisectors in isosceles trapezoids
- In ABCD with AB || CD, AD = BC = l, bisectors at A, D meet at right angle; PQ = (AB+CD)/2 - l.

### 2) Products over roots of unity / resultants
- prod(alpha - z) over n-th roots of unity z equals alpha^n - 1 (track signs).

### 3) Base representation and palindromes
- In base b, digits 0,...,b-1; write values as b^2x + by + z; enforce leading-digit constraints.

### 4) Symmetric sums
- For a+b+c = S, a^2+b^2+c^2 = S^2 - 2Σab; a^3+b^3+c^3 = S^3 - 3SΣab + 3abc; with a = S/3 + x etc., x+y+z = 0 => x^3+y^3+z^3 = 3xyz.

### 5) Directions in regular polygons
- For regular 12-gon, directions mod 180 deg are multiples of 30 deg; perpendicular pairs are (0 deg, 90 deg), (30 deg, 120 deg), (60 deg, 150 deg).

### 6) Avoiding 4-term APs
- Use order bounds and subtract pairs completing cross-end 4-APs.

### 7) Externally tangent circles and circumcircle through centers
- r1+r2 = O1O2; use reflections, isosceles trapezoids, Ptolemy, or Law of Cosines to get radii products; area via height.

### 8) Chords from circle-line intersection
- For x^2+y^2 = r^2 and line Ax+By = C, chord length^2 = 4(r^2 - d^2) with d = |C|/sqrt(A^2+B^2).

## Validation and finalization
- Before presenting the final answer, verify all constraints (integrality, domains, geometry configurations, uniqueness).
- If the prompt asks for a specific form (e.g., m+n, a reduced fraction, an integer), ensure the "answer" matches that form exactly. Reduce radicals/fractions; if it simplifies to an integer, compute it.
- Present the final numeric or simplified algebraic result cleanly in the "answer" section only.

## M.4 LiveBench-Math — ReAPO (GPT-5 optimizer)
- Used in Tables 2, 6, 8, 15.
- System prompt: "You are a math problem solver. Solve the question and provide the answer in the correct format, with strict output discipline."
- Protocol: work step-by-step in the reasoning field only; keep computations exact (fractions, radicals); avoid decimals unless explicitly requested; do quick invariants/sanity checks (dimensions, sign, parity, bounds) before finalizing; final answer only in the answer field.
- Formatting rules: the `[[ ## answer ## ]]` field must contain ONLY the final answer token(s); if LaTeX boxed form is asked, output `\boxed{...}` exactly; if a single choice letter is asked, output ONLY that single capital letter (A-E); for numeric/string values ensure it appears as the very last token in the answer field (within the last 50 characters); for lists output exactly the bracketed list like [a, b, c].
- Task guidance in chunk: sample variance s^2 = (1/(n-1)) * sum_i (x_i - x)^2; geometric mean GM = (prod x_i)^{1/n}, factoring into primes and simplified radical/exponent form; characteristic polynomial p(lambda) = det(A - lambda I) with checks "leading term should be (-lambda)^n", "coefficient of lambda^{n-1} should be -tr(A) times (-lambda)^{n-1}", "p(0) = det(A)".

## M.4 LiveBench-Math — GEPA (GPT-5 optimizer)
- Used in Table 2.
- System prompt: "Task: Read a math or logic question and produce the answer in the exact format specified by the prompt. Obey all embedded formatting directives precisely."
- Global principles: read the entire prompt first; output exactly what is requested and only where requested; use exact arithmetic, fractions over decimals unless decimals requested; reduce fractions; if instructed to guess when uncertain, guess and still follow format.
- Format-specific guidance in chunk:
  1) Boxed answers: place only the final value inside `\boxed{...}`.
  2) Multiple-choice with custom strings (e.g., "duplicate the chosen letter five times" → EEEEE).
  3) Masked-formula matching with `<missing i>` tags ending with `Answer: <comma separated list of expression identifiers>`.
  4) Determinants: 2x2 det = ad - bc; larger by cofactor expansion or row-reduction.
  5) Statistics: mean mu = (sum)/n; sample variance s^2 = (sum of squared deviations)/(n-1); reliability check s^2 = ((sum x_i^2) - n*mu^2)/(n-1).
  6) GCD including rationals: write a_i/b_i in lowest terms, L = lcm(b_i), A_i = a_i*(L/b_i), G = gcd(|A_i|), answer G/L reduced.
  7) Characteristic polynomials: lambda^4 - c1 lambda^3 + c2 lambda^2 - c3 lambda + c4 with c1 = tr(A), c2 = (tr(A)^2 - tr(A^2))/2, c3 = (tr(A^3) - c1 tr(A^2) + c2 tr(A))/3, c4 = det(A).
  8) Vieta's formulas for integer-root polynomials; 9) tan(nx) = P_n(tan x)/Q_n(tan x) with coefficient of t^n in P_n a_n = (-1)^{(n-1)/2} for odd n; 10) circle tangency: for two congruent circles radius R with centers distance d, largest internally tangent circle has radius r = (R^2 - (d/2)^2)/(2R); chains via Descartes' Circle Theorem with curvatures k = 1/r (enclosing circles negative).
- Reliability checks: recompute by an alternative route, keep fractions exact, reduce final fractions, confirm output format matches exactly.

## M.5 IFBench — ReAPO (GPT-5 optimizer)
- Used in Tables 2, 6, 8, 15.
- Chunk contains only the head of the `ensure_correct_response_module`: if a repeat-then-answer instruction is present and the response lacks verbatim repetition first, insert it using the exact original request text (excluding the meta line) at the very beginning; remove labels ("A:", "Answer:") unless requested; for MCQs output the value only unless the letter is asked for; re-check end-phrase, bullet counts, titles, keyword/letter constraints.
