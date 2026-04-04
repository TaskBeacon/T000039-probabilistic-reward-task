# Task Plot Audit

- generated_at: 2026-04-04T08:03:16
- mode: existing
- task_path: E:\Taskbeacon\T000039-probabilistic-reward-task

## 1. Inputs and provenance

- E:\Taskbeacon\T000039-probabilistic-reward-task\README.md
- E:\Taskbeacon\T000039-probabilistic-reward-task\config\config.yaml
- E:\Taskbeacon\T000039-probabilistic-reward-task\src\run_trial.py

## 2. Evidence extracted from README

- | Step | Description |
- |---|---|
- | Fixation | Central `+` for 500 ms. |
- | Face preview | Mouthless cartoon face appears for 500 ms. |
- | Mouth flash | Short or long mouth is flashed for 100 ms. |
- | Response window | The face remains visible while response is collected for up to 2.5 s. |
- | Outcome feedback | Reward feedback appears only on rewarded correct trials; otherwise a neutral frame is shown. |
- | Inter-trial interval | A short fixation interval precedes the next trial. |

## 3. Evidence extracted from config/source

- prt: phase=fixation phase, deadline_expr=face_fix_dur, response_expr=n/a, stim_expr='fixation'
- prt: phase=preview phase, deadline_expr=face_fix_dur, response_expr=n/a, stim_expr='face_outline+eye_left+eye_right'
- prt: phase=flash phase, deadline_expr=mouth_flash_dur, response_expr=n/a, stim_expr='face_outline+eye_left+eye_right+mouth_short' if stimulus_type == 'short' else 'face_outline+eye_left+eye_right+mouth_long'
- prt: phase=response phase, deadline_expr=response_duration, response_expr=response_duration, stim_expr='face_outline+eye_left+eye_right'
- prt: phase=feedback phase, deadline_expr=practice_feedback_dur, response_expr=n/a, stim_expr=outcome_stim_id
- prt: phase=iti phase, deadline_expr=iti_dur, response_expr=n/a, stim_expr='fixation'

## 4. Mapping to task_plot_spec

- timeline collection: one representative timeline per unique trial logic
- phase flow inferred from run_trial set_trial_context order and branch predicates
- participant-visible show() phases without set_trial_context are inferred where possible and warned
- duration/response inferred from deadline/capture expressions
- stimulus examples inferred from stim_id + config stimuli
- conditions with equivalent phase/timing logic collapsed and annotated as variants
- root_key: task_plot_spec
- spec_version: 0.2

## 5. Style decision and rationale

- Single timeline-collection view selected by policy: one representative condition per unique timeline logic.

## 6. Rendering parameters and constraints

- output_file: task_flow.png
- dpi: 300
- max_conditions: 1
- screens_per_timeline: 6
- screen_overlap_ratio: 0.1
- screen_slope: 0.08
- screen_slope_deg: 25.0
- screen_aspect_ratio: 1.4545454545454546
- qa_mode: local
- auto_layout_feedback:
  - layout pass 1: crop-only; left=0.032, right=0.033, blank=0.123
- auto_layout_feedback_records:
  - pass: 1
    metrics: {'left_ratio': 0.0322, 'right_ratio': 0.0331, 'blank_ratio': 0.1235}

## 7. Output files and checksums

- E:\Taskbeacon\T000039-probabilistic-reward-task\references\task_plot_spec.yaml: sha256=A34E7281ED75FFE659AB0FF4DC997707EF019CD227FB213A214E66BB290783AF
- E:\Taskbeacon\T000039-probabilistic-reward-task\references\task_plot_spec.json: sha256=950492F2D9F335760F4D92BBB7737363914B812227F0B39FC0080DFAB6272DB9
- E:\Taskbeacon\T000039-probabilistic-reward-task\references\task_plot_source_excerpt.md: sha256=9ef4b1764b28bf19cf91251d13774e639f749e0c4706f3de5b17bca351c0b971
- E:\Taskbeacon\T000039-probabilistic-reward-task\task_flow.png: sha256=C34911EE142BF4368D4981DBF0FAC78E87137D95C012DB2228B8DD24C85A45A0

## 8. Inferred/uncertain items

- Flash phase representative image was normalized to the short-mouth variant in `task_plot_spec` for rendering clarity; the runtime code still selects short vs long dynamically.
- prt:fixation phase:heuristic numeric parse from 'float(getattr(settings, 'pre_face_duration', 0.5))'
- prt:preview phase:heuristic numeric parse from 'float(getattr(settings, 'pre_face_duration', 0.5))'
- prt:flash phase:heuristic numeric parse from 'float(getattr(settings, 'mouth_flash_duration', 0.1))'
- prt:response phase:heuristic numeric parse from 'float(getattr(settings, 'response_timeout_sec', 2.5))'
- prt:feedback phase:heuristic numeric parse from 'float(getattr(settings, 'practice_feedback_duration', 1.75))'
- prt:iti phase:heuristic numeric parse from 'float(getattr(settings, 'iti_duration', 0.5))'
- unparsed if-tests defaulted to condition-agnostic applicability: choice_timeout; practice; reward_delivered; reward_tracker is None
