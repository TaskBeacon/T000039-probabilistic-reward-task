# Stimulus Mapping

## Mapping Table

| Condition | Stage/Phase | Stimulus IDs | Participant-Facing Content | Source Paper ID | Evidence (quote/figure/table) | Implementation Mode | Asset References | Notes |
|---|---|---|---|---|---|---|---|---|
| `prt` | `experimental_trial` | `fixation`, `face_outline`, `eye_left`, `eye_right`, `mouth_short`, `mouth_long`, `reward_feedback` | Full probabilistic reward trial: a short-vs-long mouth discrimination embedded in a face stimulus with controlled 3:1 reward opportunities. | `W1977576437` | The original protocol describes the probabilistic reward task structure and reward asymmetry. | `psychopy_builtin` | `config/config.yaml` | Base condition expanded into the block schedule by `generate_prt_schedule`. |
| `instruction` | `instructions` | `instruction_text` | Chinese instructions explaining that the participant should identify whether the mouth is short or long and respond as accurately as possible. | `W1977576437` | Verbal/written instructions and practice trials described in the methods section. | `psychopy_builtin` | `config/config.yaml` | Chinese adaptation with mapped keys and time limit. |
| `fixation` | `pre_trial_fixation` | `fixation` | Centered `+` fixation cross. | `W1977576437` | 500 ms fixation before stimulus presentation. | `psychopy_builtin` | `config/config.yaml` | Neutral attentional anchor. |
| `face_blank` | `stimulus_preview` | `face_outline`, `eye_left`, `eye_right` | Mouthless cartoon face. | `W1977576437` | The face appears first and the mouth is added after a brief delay. | `psychopy_builtin` | `config/config.yaml` | Built from circle/eye primitives. |
| `mouth_short` | `stimulus_flash` | `mouth_short` | Cartoon face with a short mouth line, 41 × 4 px at y = −30. | `W1977576437` | Short vs long mouth lengths are explicitly described in the protocol. | `psychopy_builtin` | `config/config.yaml` | Correct response depends on counterbalanced key mapping. |
| `mouth_long` | `stimulus_flash` | `mouth_long` | Cartoon face with a long mouth line, 47 × 4 px at y = −30. | `W1977576437` | Short vs long mouth lengths are explicitly described in the protocol. | `psychopy_builtin` | `config/config.yaml` | Correct response depends on counterbalanced key mapping. |
| `practice_feedback_correct` | `practice_feedback` | `practice_feedback_correct` | Chinese correctness cue `正确` during practice. | `W1977576437` | Two practice trials are described in the source protocol. | `psychopy_builtin` | `config/config.yaml` | Practice-only instructional feedback. |
| `practice_feedback_incorrect` | `practice_feedback` | `practice_feedback_incorrect` | Chinese error cue `错误` during practice. | `W1977576437` | Two practice trials are described in the source protocol. | `psychopy_builtin` | `config/config.yaml` | Practice-only instructional feedback. |
| `practice_feedback_timeout` | `practice_feedback` | `practice_feedback_timeout` | 未作答 | `inferred` | Missing-response clarification. | `psychopy_builtin` | `config/config.yaml` | Practice only. |
| `reward_feedback` | `outcome_feedback` | `reward_feedback` | Positive feedback such as `正确！你赢得 5 分` with cumulative bonus. | `W1977576437` | Reward feedback is shown only on rewarded correct trials. | `psychopy_builtin` | `config/config.yaml` | Reward feedback only, no negative feedback text. |
| `neutral_feedback` | `outcome_feedback` | `fixation` | Neutral fixation frame on unrewarded or incorrect trials. | `W1977576437` | The protocol specifies reward feedback only. | `psychopy_builtin` | `config/config.yaml` | Preserves timing on unrewarded trials. |
| `block_break` | `inter_block_break` | `block_break` | Timed rest screen showing block number and continuation cue. | `W1977576437` | The protocol specifies a 30-second break between blocks. | `psychopy_builtin` | `config/config.yaml` | Framework wording is inferred. |
| `good_bye` | `task_end` | `good_bye` | End-of-task completion screen. | `inferred` | Not specified in the source paper. | `psychopy_builtin` | `config/config.yaml` | Pure framework screen. |

Accepted implementation modes:
- `psychopy_builtin`
- `generated_reference_asset`
- `licensed_external_asset`

Decision rule:
- Participant-facing text should stay in `config/*.yaml` and not be hardcoded in `src/run_trial.py`.
