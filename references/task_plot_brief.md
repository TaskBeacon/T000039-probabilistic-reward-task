# Task Plot Brief

## Task

- Title: Probabilistic Reward Task
- Construct: reward responsiveness / response bias / signal detection
- Paradigm: short/long mouth discrimination with rich/lean reward contingencies.

## Rows

- Rich stimulus: correct responses have 30 reward opportunities per block.
- Lean stimulus: correct responses have 10 reward opportunities per block.
- Practice: correctness feedback only, no reward total update.

## Trial Timeline

1. Fixation: 500 ms. Show central fixation, no response.
2. Face preview: 500 ms. Show mouthless cartoon face, no response.
3. Mouth flash: 100 ms. Flash short or long mouth, no response.
4. Response window: 2500 ms. Face remains visible. Press F for short, J for long.
5. Outcome feedback: 1750 ms. Show reward feedback only on rewarded correct trials; otherwise show neutral frame.
6. ITI: 500 ms. Show fixation before next trial, no response.

## Notes

- Rich/lean assignment is counterbalanced by `subject_id mod 4`.
- Reward is +5 points on rewarded correct trials.
- Missed reward opportunities are deferred until the next correct response to the same stimulus type.
