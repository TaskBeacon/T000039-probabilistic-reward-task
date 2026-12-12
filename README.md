# Probabilistic Reward Task

![Maturity: draft](https://img.shields.io/badge/Maturity-draft-64748b?style=flat-square&labelColor=111827)

| Field | Value |
|---|---|
| Name | Probabilistic Reward Task |
| Version | v0.1.0-dev |
| URL / Repository | https://github.com/TaskBeacon/T000039-probabilistic-reward-task |
| Short Description | Chinese signal-detection reward task with short/long mouth discrimination and controlled 3:1 reward opportunities. |
| Created By | TaskBeacon |
| Date Updated | 2026-12-12 |
| PsyFlow Version | 0.1.9 |
| PsychoPy Version | 2025.1.1 |
| Modality | Behavior |
| Language | Chinese |
| Voice Name | zh-CN-YunyangNeural |

## 1. Task Overview

This task is a Chinese adaptation of the classic probabilistic reward task. Participants view a brief cartoon face stimulus and decide whether the mouth is short or long. One stimulus type is assigned the rich reward contingency and earns three times as many reward opportunities as the lean stimulus. The task is designed to measure reward responsiveness, response bias, and anhedonia-related behavior.

### Trial records and analysis

A full session exports 302 rows. The first two have `practice=true` and zero points. Filter these out for analysis. The three experimental blocks each contain 50 short and 50 long flashes. The face is drawn with circles and a filled white bar centered at (0, −30) with a width of 41 or 47 px and height of 4 px. Calibrate physical size, refresh rate and viewing distance on the target display.

- `subject_id`, `run_mode`, `counterbalance_id`, `short_key`, `long_key` and `rich_stimulus` identify the assignment. Subject ID modulo 4 selects F/J for even and J/F for odd IDs. Remainders 0 and 1 assign short as rich. Remainders 2 and 3 assign long as rich.
- `trial_index` is zero-based within a block. `trial_idx` is one-based. `schedule_seed` is the configured block seed plus 10007 times the zero-based block index. Both platforms follow the original desktop shuffle and sampling sequence.
- The response window starts at mouth offset. A timeout leaves `response_key`, `response_correct` and `choice_rt` (seconds) missing and sets `choice_timeout=true`. No key is imputed. Exclude historical rows with `choice_timeout=true` from choice analysis, even when they contain a key.
- `reward_due` marks a scheduled opportunity. An incorrect or omitted response defers that opportunity to the next correct response for the same stimulus within the same block. Each correct trial can redeem at most one. Check `pending_before`, `pending_after`, `reward_delivered`, `reward_delta` and `total_score`. Unredeemed opportunities expire at the block boundary. The cumulative score persists.
- Accuracy uses valid experimental responses. The signal-detection helper computes half natural-log ratios with a 0.5 correction in each of four cells. Bias compares rich versus lean responses and discriminability compares correct versus incorrect responses. Both are missing when a stimulus has no valid observations. Omission counts are reported separately. This task uses points and does not measure a clinical diagnosis.

## 2. Task Flow

![Task Flow](task_flow.png)

### Block-Level Flow

| Step | Description |
|---|---|
| 1. Parse mode/config | `main.py` loads the runtime mode and YAML config. |
| 2. Initialize runtime | Window, keyboard, triggers, and stimulus bank are initialized. |
| 3. Determine counterbalance | Subject ID deterministically maps to response-key and rich-stimulus assignment. |
| 4. Run instructions | The participant reads the instruction page and starts with space. |
| 5. Practice | Two practice trials provide correctness feedback only. |
| 6. Execute blocks | Three experimental blocks of 100 trials are run with controlled reward schedules. |
| 7. Rest breaks | Two 30-second rests separate the three blocks. |
| 8. Final summary | Final cumulative bonus is shown and data are saved. |

### Trial-Level Flow

| Step | Description |
|---|---|
| Fixation | Central `+` for 500 ms. |
| Face preview | Mouthless cartoon face appears for 500 ms. |
| Mouth flash | Short or long mouth is flashed for 100 ms. |
| Response window | The face remains visible while response is collected for up to 2.5 s. |
| Outcome feedback | Reward feedback appears only on rewarded correct trials; otherwise a neutral frame is shown. |
| Inter-trial interval | A short fixation interval precedes the next trial. |

### Controller Logic

| Component | Description |
|-----------|-------------|
| Schedule generator | `generate_prt_schedule(...)` creates balanced short/long trial orders and controlled reward-opportunity lists. |
| Rich/lean ratio | Each block uses 30 reward opportunities for the rich stimulus and 10 for the lean stimulus. |
| Deferred reward rule | Missed reward opportunities remain pending until the next correct response to the same stimulus type. |
| Counterbalancing | `subject_id mod 4` balances both key mapping and rich-stimulus assignment. |
| Reward tracking | `RewardTracker` accumulates bonus points and pending opportunities. |
| Signal detection metrics | Block summaries compute response-bias and discriminability style metrics for audit/logging. |

### Other Logic

| Component | Description |
|-----------|-------------|
| Practice trials | Two practice trials use correctness-only feedback and do not alter reward totals. |
| Rest breaks | The next experimental block starts automatically after 30 seconds. |
| Stimulus rendering | The face and mouth are drawn from PsychoPy primitives defined in config; no external images are required. |

## 3. Configuration Summary

All settings are defined in `config/config.yaml`.

### a. Subject Info

| Field | Meaning |
|-------|---------|
| `subject_id` | 3-digit participant identifier used for deterministic counterbalancing. |

### b. Window Settings

| Parameter | Value |
|-----------|-------|
| `size` | `[1280, 720]` |
| `units` | `pix` |
| `screen` | `0` |
| `bg_color` | `black` |
| `fullscreen` | `false` |
| `monitor_width_cm` | `35.5` |
| `monitor_distance_cm` | `60` |

### c. Stimuli

| Name | Type | Description |
|------|------|-------------|
| `fixation` | text | Centered `+` fixation cross. |
| `face_outline` | circle | Cartoon face outline. |
| `eye_left` / `eye_right` | circle | Eyes used in the face preview and response screen. |
| `mouth_short` / `mouth_long` | rect | White horizontal bars, 41 or 47 px wide. |
| `practice_feedback_correct` / `practice_feedback_incorrect` | text | Practice-only correctness feedback. |
| `reward_feedback` | text | Reward feedback with running bonus. |
| `block_break` | text | Fixed-duration rest screen between blocks. |
| `good_bye` | text | Final completion screen. |

### d. Timing

| Phase | Duration |
|-------|----------|
| Practice fixation | `0.5 s` |
| Face preview | `0.5 s` |
| Mouth flash | `0.1 s` |
| Response window | `2.5 s` |
| Reward feedback | `1.75 s` |
| Practice feedback | `1.75 s` |
| ITI | `0.5 s` |
| Block break | `30 s` |

### e. Triggers

| Event | Code |
|-------|------|
| Experiment onset | `1` |
| Experiment end | `2` |
| Block onset | `10` |
| Block end | `11` |
| Practice onset | `12` |
| Practice end | `13` |
| Fixation onset | `20` |
| Face preview onset | `21` |
| Mouth flash onset | `22` |
| Response onset | `30` |
| Short response | `31` |
| Long response | `32` |
| Response timeout | `33` |
| Reward feedback onset | `40` |
| Neutral feedback onset | `41` |
| ITI onset | `50` |

### f. Adaptive Controller

| Parameter | Value |
|-----------|-------|
| `rich_reward_trials` | `30` per experimental block |
| `lean_reward_trials` | `10` per experimental block |
| `reward_win` | `5` |
| `reward_loss` | `0` |
| `counterbalance_policy` | `subject_id_mod_4` |

## 4. Methods (for academic publication)

This implementation adapts the classic probabilistic reward task with a mouth-length signal-detection decision. On each trial, a cartoon face is shown briefly, the mouth is flashed for 100 ms, and the participant identifies whether the mouth is short or long. Reward feedback is delivered through a controlled schedule that favors one stimulus type three-to-one over the other and defers missed rewards until the next correct response to the same stimulus type.

The task yields block-wise reward totals and signal-detection style outcome measures, including reward bias and discriminability. Its main purpose is to quantify reward responsiveness and related anhedonia phenotypes while keeping the stimulus set simple, reference-aligned, and fully reproducible in PsychoPy/PsyFlow.

## Run and test

Use `python main.py` for a human session. The QA and simulation profiles each include two practice trials plus two 12-trial blocks, with three rich and one lean opportunity per block and a shorter 0.6 s response window before QA scaling.

- `psyflow-qa . --config config/config_qa.yaml --no-maturity-update` writes `outputs/qa/qa_trace.csv`.
- `python main.py sim --config config/config_scripted_sim.yaml` writes `outputs/sim/sim_trace.csv`.
- `python main.py sim --config config/config_sampler_sim.yaml` writes `outputs/sim_sampler/sim_trace.csv`.
- `python -m pytest -q tests` checks schedules, geometry, counterbalancing, tracking and metrics.
