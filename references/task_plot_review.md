# Task Plot Review

## Evidence Match

- Pass: title and construct match the Probabilistic Reward Task.
- Pass: rows reflect rich stimulus, lean stimulus, and practice contexts without fixing rich/lean to short or long.
- Pass: phase order matches README and `src/run_trial.py`: Fixation -> Face preview -> Mouth flash -> Response window -> Outcome feedback -> ITI.
- Pass: timing labels match config: 500 ms fixation, 500 ms face preview, 100 ms mouth flash, 2500 ms response, 1750 ms feedback, 500 ms ITI.
- Pass: response mapping shows F=short and J=long.
- Pass: reward feedback is shown only as scheduled +5 reward or neutral frame, with practice feedback separated.
- Pass: counterbalanced rich/lean assignment is not hard-coded in the image.

## Visual Quality

- Pass: labels and timings are readable.
- Pass: generated timeline content stays below the header band.
- Pass: fixed title and Construct subtitle are centered.
- Pass: top-right TaskBeacon logo lockup is borderless and non-overlapping.
- Pass: no generated title, logo, watermark, people, devices, or decorative scene is present.

## README Embed

- Pass: `README.md` contains `## 2. Task Flow`.
- Pass: the section embeds `![Task Flow](task_flow.png)`.
- Pass: final image is saved as `task_flow.png`; raw timeline is saved as `references/task_plot_timeline_raw.png`.
