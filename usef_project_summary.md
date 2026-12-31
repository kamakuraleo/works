# USEF Project Summary: Predicting Wavelength-Dependent Phototaxis in *Euglena gracilis*

*Compiled December 30, 2026 from our conversations. This is a research aid, not part of your submission. Your research plan, abstract, poster and citations must be written in your own words, and you should read every source yourself. Keep this alongside your AI-use log.*

---

## 1. Where the project stands

**Working topic:** Whether a mathematical model of how light is captured by the photoreceptor can predict *Euglena gracilis* phototaxis at wavelengths and in cultures the model was never fitted on.

**Original idea (first draft):** Microbes and cosmic/stellar radiation, with applications to bioremediation, landfills, chemotherapy and diabetes. We narrowed this because those applications are far beyond what a lab experiment could show.

**Current direction**
- Primary organism: *Euglena gracilis*. Possible comparison organism: *Chlamydomonas reinhardtii*. Cyanobacteria stay in the literature review only.
- Inputs: wavelength, photon flux, and (later) temporal pattern of light.
- Outputs: a population-level measure (e.g., accumulation toward the light) as the likely primary outcome; directional bias and speed as secondary outcomes, kept separate.
- Key design idea: fit on some wavelengths and independent cultures, test on held-out ones, and compare against simpler baseline models.

**Decisions you have made**
- *Euglena* as the leading primary organism, with other organisms of similar trial properties as comparisons.
- You will write the poster, the research plan and the written report yourself.
- Goals: USEF Mission Math Award, a recognition in a biology-related field, and ISEF.
- You are recording our conversations because documenting AI use is required.

---

## 2. Calendar and logistics

- **USEF Senior division:** setup Monday March 8, 2027 (3-5 pm); judging Tuesday March 9 (10 am-3 pm, arrive by 9:45); awards Friday March 12. Bring your board, lab notebook and ISEF forms.
- **Registration dates** (opens Jan 25, deadline Feb 10) come from earlier notes. Verify them on the USEF site.
- **District fair date: still unknown.** Seniors must pre-register with USEF *before* their district fair, and the district fair likely falls before March 8. Find this date first.
- **Proposed internal milestones** (adjust to your district date): Dec 31 research question and hypothesis; Jan 7 model framework; Jan 14 experimental design and equipment; Jan 21 approvals; Feb 5 preliminary data; Feb 15 analysis; Mar 2 poster and report; Mar 7 final preparation.
- Start the paperwork in parallel with planning, not after it.

---

## 3. Rules and forms (2026-27 ISEF rules, which USEF follows)

**Forms every project files:** 1 (Adult Sponsor Checklist), 1A (Student Checklist), Research Plan, 1B (Approval Form), 2A (Student Support Disclosure). Form 1B is the one you upload at pre-registration.

**Possible additional forms:** 3 (risk assessment), 2B (qualified scientist), 2C (work at a regulated research institution, e.g., a college lab), 6A (hazardous biological agents).

**Important correction I made earlier:** the 2026-27 rulebook exempts studies involving protists and archaea from *prior* committee review, though they still need Form 3. *Euglena* and *Chlamydomonas* are generally classed as protists, but **confirm this with your review committee and ask whether Form 6A is also required.** Cyanobacteria are not exempt.

**Research plan must include:** rationale; research question, hypothesis and expected outcomes; materials; procedures; risk and safety; data analysis; bibliography. It must be completed before experimentation. Changes after approval need re-approval before data collection resumes (if approval applies to your project).

**Generative AI:** may be used as a resource if cited and acknowledged, but may not write your research plan, abstract, poster or citations. Everything must be in your own words. I found no USEF-specific AI policy, so check with USEF and read Society for Science's generative-AI guidance. Keep a dated log.

**Display:** live organisms and liquids are not allowed at the ISEF booth. Plan photos or video of cultures. Confirm USEF's display rules.

**Categories:** your project fits Computational Biology, Biological Physics or Microbiology better than Biochemistry. Choose by what the research actually is. Confirm USEF's category list at pre-registration.

**Mission Math Award:** rewards strong and effective use of mathematics.

---

## 4. Literature findings (verify each against the original paper)

### Euglena models and single-cell work
- **Giometto et al. 2015, PNAS 112(22):7045-7050.** Used 469 nm blue and 627 nm red LEDs. Red caused no response. Accumulation peaked near 5.5 W/m² and cells moved away at higher intensity. A Keller-Segel model with a generalized receptor law fit best among 18 forms (compared with AIC), and an intensity-only model beat ones including light direction. Single-cell tracks: 330 in uniform light fit an Ornstein-Uhlenbeck process; 130 in non-uniform light showed no detectable net drift over 60 s (drift about 7% of swimming speed). Cells accumulated at the channel top (gravitaxis).
- **Lei et al. 2025, PLOS Comput Biol 21(8):e1013287.** Neural-network model trained on simple light patterns predicted tumbling fraction under other patterns (test errors about 2% for slow changes; a one-variable model failed with fast changes). Predicts tumbling fraction, varies intensity over time, not wavelength.
- **Li et al. 2025, Phys Rev Lett 134:108301.** Run lengths follow long-tailed (Levy-walk-like) distributions that depend on light intensity; in gradients cells bias runs up the gradient.
- **Tsang and Riedel-Kruse 2024, PNAS 121(47):e2408082121.** Positive phototaxis via biased random walk, negative via helical klinotaxis; switching between two flagellar beat states. Related: Tsang et al. 2018, Nature Physics 14:1216-1222 (polygonal swimming).
- **Muku et al. 2023, Front Cell Dev Biol 11:1133028.** Paths averaged over 1 s showed no bias; over 10 s showed bias. Speed did not appear to depend on the light environment.
- **Ogawa et al. 2016, PLOS ONE 11(12):e0168114.** Cell flux depends on light gradient; favorable intensity reported in photon-flux units.

### Receptor biology
- **Iseki et al. 2002, Nature 415:1047-1051.** Photoactivated adenylyl cyclase (PAC), a blue-light flavoprotein receptor in the photosensing organelle.
- **Yoshikawa et al. 2005, Photochem Photobiol Sci 4:727-731.** PAC activation peaks in UV-B/C, UV-A and blue; reciprocity between fluence rate and duration held across 2-50 µmol m⁻² s⁻¹.
- **Häder and Iseki 2017 review** (in *Euglena: Biochemistry, Cell and Molecular Biology*). PAC mediates step-up photophobic response and phototaxis; photokinesis has a different action spectrum (supports modeling bias and speed separately).

### Other organisms
- ***Chlamydomonas*:** Arrieta et al. 2017 (Sci Rep 7:3447; acclimation time about 31.84 s); Laroussi et al. 2024 (short-term memory, Soft Matter); Ramamonjy et al. 2022 (PRL 128:258101; strongly nonlinear response). *Correction: Ramamonjy et al. studied Chlamydomonas, not Euglena.*
- **Cyanobacteria** (Chau 2017, an information-integration paper in 2020, Menon 2021 review, Lamparter 2024 review): found in earlier searches; look up and re-verify.
- ***E. coli* chemotaxis:** well-developed single-cell run-and-tumble models linked to population equations (Keller-Segel).

### What the literature suggests
1. Single-cell models of Euglena and shared frameworks (run-and-tumble, Keller-Segel) exist. Do not claim otherwise.
2. A wavelength-resolved *Euglena* study with held-out wavelengths and independent cultures was not found in my searches. That is not proof it does not exist, so have a mentor confirm.
3. Single-cell directional bias is small and timescale-dependent. Speed may barely change with light in some regimes.
4. Biphasic response: positive phototaxis at low intensity, negative at high.

---

## 5. Science and design lessons

- **Photon flux, not power:** photons at different wavelengths carry different energy, so calibrate photons per second per area.
- **Action spectrum vs. absorption spectrum:** a receptor's absorption peak need not match the strongest behavioral response (multiple receptors, signaling efficiency, adaptation, photosynthesis effects).
- **Phototaxis vs. photokinesis:** direction and speed are different responses. Report them separately.
- **Directional bias:** B = mean of cos(theta), where theta is the angle between a cell's movement and the direction toward the light. B near zero does not mean cells are stationary.
- **Pseudoreplication:** hundreds of cells from one culture are one culture. Count independent cultures as replicates.
- **Confounds:** temperature (heating), observation light triggering the cells (use red/far-red for imaging), growth phase, illumination history, cell density.
- **Orientation model idea:** with dθ = -a·sinθ dt + noise, the steady-state distribution gives B = I1(κ)/I0(κ); a possible link between single-cell parameters and bias.
- **Correlation vs. causation:** matching spectral peaks is correlation. Causal claims need interventions such as mutants and rescues, which are beyond this project.

---

## 6. Designing the held-out test (illustrative example)

- **Grid:** e.g., 4 wavelengths in the responsive blue-green range + a red control, 3 photon fluxes, 3-4 independent cultures.
- **Held-out:** a wavelength (and/or an entire culture) never used for fitting.
- **Workflow:** pilot, then freeze the model and criteria in writing, fit, predict in writing, measure, score, rotate which condition is held out.
- **Baselines (choose your own, 2-3):** e.g., wavelength-blind, photon-flux only, published intensity-only law, a null model. Each should differ from your model by one idea.
- **Scoring:** mean absolute error or RMSE on held-out data; held-out R²; skill score (1 - model error / baseline error); leave-one-wavelength-out and leave-one-culture-out cross-validation; AIC to penalize complexity; bootstrap by whole cultures for confidence intervals.
- **Success threshold:** based on replicate-to-replicate variation (measured in a pilot), set *before* seeing results. A 10% tolerance may be smaller than measurement noise.
- **Pilot checkpoint:** decide in January whether single-cell bias is detectable or a population measure should carry the project.

---

## 7. Hypothesis: how to build it

Hypothesis = essentials, in a few sentences: what is predicted, fit vs. held-out sets, baselines, success criterion, failure meaning. Details (equations, metrics, cross-validation scheme, replicate counts) go in the research plan.

**Steps to answer in your own words**
1. What are you predicting (main outcome)?
2. What is the model, in plain words?
3. What do you fit on, and what do you hide?
4. What must it beat, and why?
5. How will you score it?
6. What would failure mean?
7. Assemble into 2-3 sentences. Use "[to be set after pilot]" for unknowns.

**Skeleton:** *I hypothesize that [model idea], fitted on [fit set], will predict [outcome] for [held-out set] with lower [metric] than [baselines], by more than [noise measure]. If not, I will conclude [failure meaning].*

**Feedback on your drafts so far:** keep your honest closing line, the organism name and the held-out idea. Cut or soften big medical claims (mention cancer at most once, as a hope). Avoid "accurately predict" without a number. Reword the gap claim as "in the papers I found." Define "80% accuracy" if used; for continuous outcomes use an error measure. State the reference as the *measured* value.

---

## 8. Equipment and mentors

- **Light measurement:** a PAR/quantum sensor is the best fit for visible LEDs (borrowing from SLCC is an option). Fallbacks: an optical power meter plus conversion with E = hc/lambda, or a spectrometer for verifying LED spectra. The nearby university did not have a PAR meter.
- **Imaging:** Brighton High School has microscopes. Check for camera/phone adapters, objectives (4x/10x), frame rate, red filter or red illumination, and stability. Free tracking tools: Fiji/TrackMate, Python trackpy.
- **Cultures:** check supply source, supervision, feeding, disposal and timeline with your biology contact and review committee. Ask where work can be done (school lab typical).
- **People to approach:** physics teacher (experimental representative), a biology teacher/mentor, your fair coordinator or review committee, and a university or SLCC contact for feedback.

**Question list to bring** is in the conversation (light, imaging, space and time; biology and culture; forms and approvals; loans from SLCC; project-level feedback). Bring a one-page summary of your question, variables and outputs.

---

## 9. To-do list

- [ ] Find the district fair date and review committee contact.
- [ ] Start the lab notebook (required for seniors).
- [ ] Confirm form requirements (1, 1A, 1B, 2A, 3, and whether 6A applies).
- [ ] Meet your physics teacher and a biology mentor with the question list.
- [ ] Request a PAR meter loan or choose a light-calibration fallback.
- [ ] Read Giometto 2015, Lei 2025 and Li 2025 in full; take notes on what each held out and measured.
- [ ] Search Google Scholar and PubMed: *Euglena* with "action spectrum", "wavelength", "single-cell tracking", "held-out".
- [ ] Write your own hypothesis draft (steps in section 7) and research question statement.
- [ ] Choose 2-3 baselines in your own words, with reasons.
- [ ] Draft a grid of wavelengths, fluxes and cultures; pick a held-out set.
- [ ] Keep a dated AI-use log; write all citations yourself.

---

## 10. Open items I could not verify

- District fair date, USEF pre-registration timing and exact category names.
- Whether Form 6A is required for your protists, and how your committee classes them.
- Whether anyone has done wavelength-resolved, held-out-culture validation for *Euglena* single cells. Ask a mentor to review your gap statement.
- How many distinct wavelengths give a usable *Euglena* response with the LEDs you can obtain.
