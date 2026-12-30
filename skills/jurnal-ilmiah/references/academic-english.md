# Academic English Style Guide (Scopus Q1–Q3 & SINTA 1 Standard)

Use this reference when drafting, editing, or translating English manuscripts or bilingual abstracts. Quantitative cadence and anti-AI rules are calibrated on **12,013 English abstracts and 718 full-text IMRaD articles** across Scopus Q1–Q3 and SINTA 1 (3.97 million body words; see `references/pola-korpus-scopus-sinta.md`, and `references/rumus-tabel-gambar-layout.md` for equations, tables, figures, and layout). **Always prioritize the target journal's author guidelines.**

## 1. Prose Cadence, *Burstiness* & Tier-Appropriate Voice

- **Vary sentence length naturally.** Do not write uniform 20-word sentences back to back. Empirical full-text body averages:
  - **Scopus Q1:** mean **24.7 words** (median 23, IQR 17–31, **CV 0.453**; 11.5% ≤12, 47.6% 13–25, 40.8% >25).
  - **Scopus Q2:** mean **24.1 words** (median 23, IQR 17–30, **CV 0.428**).
  - **Scopus Q3:** mean **23.3 words** (median 22, IQR 16–29, **CV 0.450**).
  - **SINTA 1 (EN):** mean **22.2 words** (median 20, IQR 14–28, **CV 0.489**; 17.7% ≤12, 51.3% 13–25, 31.0% >25).
- Follow a dense technical sentence with a shorter, crisp statement that states the takeaway or contrast.
- **Match voice to journal tier:**
  - **Scopus Q1–Q2** freely use active first-person plural (`we/our/us`: **4.2–5.1/1k words**) where it clarifies agency (*"We trained five folds…"*, *"Our ablation shows…"*), alongside passive methods prose (9.5–10.8/1k).
  - **SINTA 1 (EN)** strongly prefers impersonal prose (`this study/paper`: **2.01/1k**; `we/our/us`: **0.56/1k**). Check recent issues of the target journal.
- Avoid contractions (*don't, isn't, can't*) and vague modifiers (*a lot of, get, big, thing, stuff, kind of*).

## 2. De-AI-ifying Academic English (Scopus Q1–Q3 Baseline)

In 624,931 words of Scopus Q1 full-text articles, classic LLM filler words are near zero (`0.000–0.048` per 1,000 words). Apply these filters on every draft:

- **Throttle or cut AI-overused lexicon:**
  - Absent in Q1 (`0.000/1k`): *delve, tapestry, testament, realm, embark, in today's*.
  - Ultra-rare (`<0.01/1k`): *harness, meticulous, groundbreaking, seamlessly, paramount, it is worth noting, transformative, multifaceted*.
  - Keep rare (`<0.05/1k`): *plays a crucial role, foster, intricate, landscape, pivotal, underscore*.
  - Prefer plain scholarly verbs and nouns: *examine, test, evaluate, show, indicate, limit, increase, reduce, remain, context, setting*.
- **Cut participial tail padding:** avoid appending `", thereby highlighting…"`, `", underscoring the importance of…"`, `", demonstrating the potential of…"`, or `", showcasing…"` to every result sentence. In Q1–Q3 prose these occur only `0.7–1.0/1k` words (SINTA 1: `0.29/1k`). End the sentence on the empirical finding, or write a concrete follow-up sentence.
- **Keep em-dashes (`—`) sparse:** empirical rate is **0.42–0.70/1k** in Scopus Q1–Q3 and **0.12/1k** in SINTA 1 (roughly 0–2 in an entire paper, often zero in abstracts). Prefer commas, parentheses, semicolons, or separate sentences.
- **Avoid transition-adverb chains:** in Scopus Q1, `However` (0.68/1k) is common, whereas `Additionally` (0.32/1k), `Furthermore` (0.28/1k), and `Moreover` (0.20/1k) are used sparingly. Anchor cohesion with the previous sentence's subject (*"This accuracy drop stems from…"*) instead of stacking `Furthermore, … Moreover, … Additionally, …`.
- **Keep paragraphs narrative & skip mechanical tricolons:** typical Scopus Q1–Q3 paragraphs hold 4–5 sentences (Introduction 4.7, Discussion 5.0, Abstract 7.0) with `< 2%` bullet lines. Do not force every claim into *"threefold"* or *"X, Y, and Z"* lists.

## 3. Verb Tense by IMRaD Section

| Section | Preferred Tense | Example |
| --- | --- | --- |
| Introduction — established background | Present simple | *"Deep learning is widely used in medical imaging."* |
| Introduction — prior work | Past simple or Present perfect | *"Smith et al. reported…"* / *"Recent studies have shown…"* |
| Introduction — paper goal | Present simple (avoid *"will"*) | *"This paper proposes a lightweight architecture…"* |
| Methods | Past simple | *"Images were resized to 224 × 224 pixels."* |
| Results | Past simple | *"The model achieved an F1-score of 92.4%."* |
| Discussion — interpreting findings | Present simple | *"These findings suggest that regularization improves generalization."* |
| Discussion — limitations & future work | Present / modal | *"This study has several limitations. Future work should evaluate…"* |

## 4. Hedging vs Overclaiming

| Avoid overclaiming | Use calibrated hedging |
| --- | --- |
| *proves that* | *suggests that / provides evidence that* |
| *always outperforms* | *outperforms the tested baselines under…* |
| *perfectly eliminates* | *substantially reduces* |
| *very unique / groundbreaking / huge* | *distinct / notable / substantial* |
| *obviously / clearly shows* | *indicates / appears to show* |

## 5. Common Indonesian → English Pitfalls

| Common mistake | Correction |
| --- | --- |
| *researches* | **research** (uncountable), or **studies / papers** |
| *based from* | **based on** |
| *comprise of / consist from* | **comprise** or **consist of** |
| *the result shows that* (plural data) | **the results show that** |
| *according to the writer / author think* | **this study argues / we suggest** |
| *Along with the development of technology…* | Cut cliché; start directly with the domain problem. |
| *In this paper, we will discuss…* | **This paper examines / presents…** |
| *have a very big impact* | **exerts a significant effect / markedly affects** |
| *can be seen in Table 1 below* | **is shown in Table 1** (avoid positional *below/above* if layout shifts) |
| *data* agreement | Follow journal consistently (*"data were"* plural vs *"data was"* singular). |

## 6. Mechanics & Consistency

- **US vs UK spelling:** choose one standard (`analyze/color/modeling` vs `analyse/colour/modelling`) and stay consistent throughout the manuscript, references excluded.
- **Numbers & decimals:** use a period for decimals (`92.4%`) and comma for thousands (`10,000`). Spell out integers below ten when starting a sentence.
- **Acronyms:** define once on first use in the abstract (if repeated) and again in the main text (*"Convolutional Neural Networks (CNNs)"*), then reuse consistently.
