# Task Logic Audit

## 1. Paradigm Intent

- Task: Probabilistic Reward Task
- Primary construct: reward responsiveness / response bias / anhedonia-related reward processing
- Manipulated factors:
  - mouth stimulus identity: short vs long
  - reward contingency: rich vs lean stimulus with a 3:1 reward-opportunity ratio
  - block structure: repeated experimental blocks
  - counterbalancing: subject-id-based mapping of keys and rich stimulus
- Dependent measures:
  - accuracy
  - response bias
  - discriminability
  - cumulative reward
  - response time
- Key citations:
  - `W1977576437` - primary probabilistic reward task protocol
  - `W2157813419` - reinforcement-learning / anhedonia framing
  - `W2128472904` - reward-circuit background
  - `W3030446149` - modern anhedonia review

## 2. Block/Trial Workflow

### Block Structure

- Total blocks: 3 experimental blocks in human mode; QA/sim configs use shorter validation blocks for rapid checks.
- Trials per block: 100 in human mode; 12 in QA/sim validation profiles.
- Randomization/counterbalancing:
  - `subject_id mod 4` assigns short/long key order and rich-stimulus assignment.
  - Each block contains a balanced short/long mouth schedule.
  - Reward opportunities are scheduled at a 3:1 ratio for rich vs lean stimulus.
- Condition generation method:
  - Custom generator `generate_prt_schedule(...)`.
  - Built-in `BlockUnit.generate_conditions(...)` is not sufficient because the task needs both trial-order balancing and reward-opportunity bookkeeping on the same generated condition list.
  - Generated condition data shape: immutable PRTCondition records with `block_idx`, `trial_idx`, `stimulus_type`, `rich_stimulus`, `reward_due`, and `reward_role`.
- Runtime-generated trial values:
  - Timeouts preserve a missing choice and RT. No fallback key is drawn.
  - Reward delivery uses a per-block `RewardTracker` with pending reward carryover.
  - Trial order is reproducible through `block_seed` entries in config.

### Trial State Machine

List each state in order with entry/exit conditions:

1. State name: `instructions`
   - Onset trigger: none
   - Stimuli shown: `instruction_text`
   - Valid keys: `space`
   - Timeout behavior: wait until participant continues
   - Next state: practice block
2. State name: `practice_fixation`
   - Onset trigger: `pre_face_onset`
   - Stimuli shown: `fixation`
   - Valid keys: none
   - Timeout behavior: fixed 500 ms
   - Next state: `practice_face_preview`
3. State name: `practice_face_preview`
   - Onset trigger: `face_preview_onset`
   - Stimuli shown: `face_outline`, `eye_left`, `eye_right`
   - Valid keys: none
   - Timeout behavior: fixed 500 ms
   - Next state: `practice_mouth_flash`
4. State name: `practice_mouth_flash`
   - Onset trigger: `mouth_flash_onset`
   - Stimuli shown: face plus `mouth_short` or `mouth_long`
   - Valid keys: none
   - Timeout behavior: fixed 100 ms
   - Next state: `practice_response`
5. State name: `practice_response`
   - Onset trigger: `response_onset`
   - Stimuli shown: face outline with eyes
   - Valid keys: short-key and long-key responses
   - Timeout behavior: response window capped at 2500 ms
   - Next state: `practice_feedback`
6. State name: `practice_feedback`
   - Onset trigger: `neutral_feedback_onset`
   - Stimuli shown: `practice_feedback_correct`, `practice_feedback_incorrect` or `practice_feedback_timeout`
   - Valid keys: none
   - Timeout behavior: fixed practice-feedback duration
   - Next state: `practice_iti`
7. State name: `practice_iti`
   - Onset trigger: `iti_onset`
   - Stimuli shown: `fixation`
   - Valid keys: none
   - Timeout behavior: fixed ITI duration
   - Next state: next practice trial or experimental block
8. State name: `exp_fixation`
   - Onset trigger: `pre_face_onset`
   - Stimuli shown: `fixation`
   - Valid keys: none
   - Timeout behavior: fixed 500 ms
   - Next state: `exp_face_preview`
9. State name: `exp_face_preview`
   - Onset trigger: `face_preview_onset`
   - Stimuli shown: `face_outline`, `eye_left`, `eye_right`
   - Valid keys: none
   - Timeout behavior: fixed 500 ms
   - Next state: `exp_mouth_flash`
10. State name: `exp_mouth_flash`
    - Onset trigger: `mouth_flash_onset`
    - Stimuli shown: face plus `mouth_short` or `mouth_long`
    - Valid keys: none
    - Timeout behavior: fixed 100 ms
    - Next state: `exp_response`
11. State name: `exp_response`
    - Onset trigger: `response_onset`
    - Stimuli shown: face outline with eyes
    - Valid keys: short-key and long-key responses
    - Timeout behavior: response window capped at 2500 ms
    - Next state: `exp_feedback`
12. State name: `exp_feedback`
    - Onset trigger: `reward_feedback_onset` when reward is delivered, otherwise `neutral_feedback_onset`
    - Stimuli shown: `reward_feedback` or `fixation`
    - Valid keys: none
    - Timeout behavior: fixed feedback duration
    - Next state: `exp_iti`
13. State name: `exp_iti`
    - Onset trigger: `iti_onset`
    - Stimuli shown: `fixation`
    - Valid keys: none
    - Timeout behavior: fixed ITI duration
    - Next state: next trial
14. State name: `block_break`
    - Onset trigger: none
    - Stimuli shown: `block_break`
    - Valid keys: none
    - Timeout behavior: fixed 30-second pause between adjacent blocks
    - Next state: next block
15. State name: `good_bye`
    - Onset trigger: none
    - Stimuli shown: `good_bye`
    - Valid keys: `space`
    - Timeout behavior: wait until participant continues
    - Next state: experiment end

## 3. Condition Semantics

For each condition token in `task.conditions`:

- Condition ID: `prt`
- Participant-facing meaning: every experimental trial is a short-vs-long mouth discrimination trial with a counterbalanced rich stimulus.
- Concrete stimulus realization: a mouthless cartoon face is previewed, then a short or long mouth is flashed for 100 ms over the same face outline.
- Outcome rules: correct responses on rewarded trials receive positive feedback and bonus points; unrewarded or incorrect trials receive a neutral screen, and missed rewards can be deferred until the next correct response of the same stimulus type.

Also document where participant-facing condition text/stimuli are defined:

- Participant-facing text source: config stimuli in `config/config.yaml`, especially `instruction_text`, `practice_feedback_*`, `reward_feedback`, `block_break`, and `good_bye`.
- Why this source is appropriate for auditability: it keeps participant wording localized in YAML, separate from trial flow logic, and easy to review without reading code.
- Localization strategy: Chinese participant text lives in config; the runtime uses `SimHei` and formatting placeholders so wording can be changed without editing `src/run_trial.py`.

## 4. Response and Scoring Rules

- Response mapping: short response uses the configured short key, long response uses the configured long key.
- Response key source: config fields `task.short_key` and `task.long_key`, overwritten at runtime by deterministic counterbalancing.
- If code-defined, why config-driven mapping is not sufficient: the mapping is config-driven; code only resolves the counterbalanced assignment from `subject_id`.
- Missing-response policy: no response key, RT or correctness is imputed. A due reward remains pending until a correct same-type response in that block.
- Correctness logic: a response is correct only when it is not a timeout and the key matches the stimulus-specific correct key.
- Reward/penalty updates:
  - correct rewarded trials deliver `reward_win`
  - incorrect or unrewarded trials deliver `reward_loss` / neutral feedback
  - no negative penalty is applied in the current protocol
- Running metrics:
  - cumulative reward
  - pending reward before/after each trial
  - reward delivered flag
  - accuracy
  - response-bias and discriminability summaries (`log_b`, `log_d`)

## 5. Stimulus Layout Plan

For every screen with multiple simultaneous options/stimuli:

- Screen name: instruction
  - Stimulus IDs shown together: `instruction_text`
  - Layout anchors (`pos`): centered
  - Size/spacing (`height`, width, wrap): height 28, `wrapWidth` 1000
  - Readability/overlap checks: single text block, no overlap risk
  - Rationale: large centered multiline Chinese instruction text is easiest to parse before the task starts
- Screen name: face preview / response / flash
  - Stimulus IDs shown together: `face_outline`, `eye_left`, `eye_right`, plus `mouth_short` or `mouth_long` during flash
  - Layout anchors (`pos`): face at center, eyes at approximately `(-32, 26)` and `(32, 26)`, mouth at `y = -30`
  - Size/spacing (`height`, width, wrap): primitive geometry only; no text wrap on this screen
  - Readability/overlap checks: eyes and mouth are spatially separated from the face outline and each other
  - Rationale: the cartoon face must remain visually consistent across trials while the mouth length carries the discrimination signal
- Screen name: practice feedback / reward feedback
  - Stimulus IDs shown together: one centered text stimulus
  - Layout anchors (`pos`): centered
  - Size/spacing (`height`, width, wrap): height 38-40, `wrapWidth` 980
  - Readability/overlap checks: one text block only, using a large font
  - Rationale: feedback should be legible without adding extra visual clutter
- Screen name: block break / goodbye
  - Stimulus IDs shown together: one centered text stimulus
  - Layout anchors (`pos`): centered
  - Size/spacing (`height`, width, wrap): height 28-30, `wrapWidth` 980
  - Readability/overlap checks: multiline text remains centered on 1280 x 720 displays
  - Rationale: rest and exit screens should be calm, legible, and brief

## 6. Trigger Plan

Map each phase/state to trigger code and semantics.

| Phase/State | Trigger | Semantics |
|---|---:|---|
| `instructions` | none | Instruction screen follows the experiment onset marker. |
| `exp_onset` | `1` | Experiment begins. |
| `practice_onset` | `12` | Practice trials begin. |
| `practice_end` | `13` | Practice block ends. |
| `block_onset` | `10` | Experimental block begins. |
| `block_end` | `11` | Experimental block ends. |
| `pre_face_onset` | `20` | Fixation / pre-face interval starts. |
| `face_preview_onset` | `21` | Mouthless face preview starts. |
| `mouth_flash_onset` | `22` | Short or long mouth flash starts. |
| `response_onset` | `30` | Response window opens. |
| `short_response` | `31` | Short-key response is recorded. |
| `long_response` | `32` | Long-key response is recorded. |
| `response_timeout` | `33` | Response window expires without a valid choice. |
| `reward_feedback_onset` | `40` | Reward feedback is shown on rewarded correct trials. |
| `neutral_feedback_onset` | `41` | Neutral outcome / practice feedback is shown. |
| `iti_onset` | `50` | Inter-trial interval begins. |
| `good_bye` | none | Completion screen waits for continue key. |
| `exp_end` | `2` | Experiment closes after the goodbye screen. |

## 7. Architecture Decisions (Auditability)

- `main.py` runtime flow style: simple mode-aware single flow with explicit `human`, `qa`, and `sim` branches.
- `utils.py` used? yes
- If yes, exact purpose: counterbalance resolution, reward tracking, schedule generation, and signal-detection metrics.
- Custom controller used? yes
- If yes, why PsyFlow-native path is insufficient: the task needs both balanced mouth-order generation and reward-opportunity scheduling with deferred reward carryover, which cannot be represented by a plain condition label alone.
- Legacy/backward-compatibility fallback logic required? no

## 8. Inference Log

List any inferred decisions not directly specified by references:

- Decision: response timeout cap set to 2500 ms.
  - Why inference was required: the paper emphasizes a 2500 ms analysis cutoff rather than a runtime screen duration.
  - Citation-supported rationale: the software cap matches the published cutoff and keeps the QA flow bounded.
- Decision: unrewarded trials use a neutral fixation screen.
  - Why inference was required: the protocol describes reward feedback, but not a separate unrewarded-screen asset.
  - Citation-supported rationale: a neutral screen preserves the timing structure without introducing negative feedback.
- Decision: block break wording is implemented in Chinese.
  - Why inference was required: the paper specifies a fixed rest period, not the exact participant-facing text.
  - Citation-supported rationale: the pause duration and block structure are documented in the paper.
- Decision: QA/sim configs use shorter durations and fewer trials.
  - Why inference was required: validation profiles must be runnable quickly while still covering the full phase structure.
  - Citation-supported rationale: validation mode is a framework concern, not a participant protocol change.

### Implementation clarifications (2026-12-12)

- The BlockUnit custom generator couples a balanced stimulus order with the fixed within-class reward quotas. Frozen schedule entries support the framework's condition logging. Per-block seeds use the original desktop formula. Practice always presents short then long without reward.
- The task uses a single configured response duration, measured from mouth offset. Each trial can deliver at most one pending reward for the current stimulus. Both queues expire at block end while total points persist. Only two inter-block breaks are shown.
- The four stimulus/accuracy cells exclude practice and omissions. Accuracy uses valid responses. Half natural-log ratios use a 0.5 correction per cell and require responses to both stimulus types. Those analytic choices and the omission display are implementation decisions.
- QA and simulation use two blocks of 12 experimental trials with 3 and 1 reward opportunities. Short timings are validation settings only.

## Contract Note

- Participant-facing labels/instructions/options should be config-defined whenever possible.
- `src/run_trial.py` should not hardcode participant-facing text that would require code edits for localization.
