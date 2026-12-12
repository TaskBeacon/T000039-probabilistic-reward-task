# CHANGELOG

All notable development changes for `T000039-probabilistic-reward-task` are documented here.

## Unreleased (2026-12-12)

- Replaced unhashable block rows with immutable conditions and retained the original desktop schedule.
- Preserved missing responses, corrected stimulus-specific hit flags and excluded omissions and practice from valid-response metrics. Simulated choices now follow the participant's actual key mapping.
- Aligned mouth geometry, timings and deferred reward rules across platforms. Kept rest screens only between blocks.
- Added schedule, identity and reward fields to traces, corrected short-profile reward ratios, and added regression tests.

## [0.1.1-dev] - 2026-06-20

### Added
- Added a PRT-specific trial pipeline with short/long mouth discrimination, controlled reward opportunities, and deferred reward delivery.
- Added reference-curated literature files for the source protocol, anhedonia meta-analysis, reward-circuit review, and modern anhedonia review.
- Added signal-detection metric helpers for response-bias and discriminability style summaries.
- Added a PRT-specific simulation responder.

### Changed
- Replaced the one-armed-bandit scaffold with a mouth-based probabilistic reward task.
- Reworked configs to three experimental blocks, fixed rest breaks, 2 practice trials, and 3:1 rich/lean reward opportunities.
- Updated participant-facing Chinese instructions, feedback text, and task metadata for the new paradigm.
- Updated mouth stimuli from unsupported line definitions to open ShapeStim definitions.

### Fixed
- Routed timeout fallback randomness through seeded trial RNG derived from task seed, block, trial, and salt.
- Updated `taskbeacon.yaml` to the current `contracts.taps` and `runtime.profile: psyflow` schema.
