from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Any


@dataclass(frozen=True)
class CounterbalanceAssignment:
    short_key: str
    long_key: str
    rich_stimulus: str
    counterbalance_id: int


@dataclass(frozen=True)
class PRTCondition:
    block_idx: int
    trial_idx: int
    stimulus_type: str
    rich_stimulus: str
    reward_due: bool
    reward_role: str

    def __str__(self) -> str:
        group = "rich" if self.stimulus_type == self.rich_stimulus else "lean"
        return f"{self.stimulus_type}_{group}_{'due' if self.reward_due else 'standard'}"


class RewardTracker:
    """Track cumulative reward and deferred reward opportunities."""

    def __init__(self, initial_reward: int = 0):
        self.cumulative_reward = int(initial_reward)
        self.pending_rewards: dict[str, int] = {"short": 0, "long": 0}
        self.block_reward_due: dict[str, int] = {"short": 0, "long": 0}
        self.block_reward_delivered: dict[str, int] = {"short": 0, "long": 0}

    def begin_block(self) -> None:
        self.pending_rewards = {"short": 0, "long": 0}
        self.block_reward_due = {"short": 0, "long": 0}
        self.block_reward_delivered = {"short": 0, "long": 0}

    def update_trial(
        self,
        stimulus_type: str,
        reward_due: bool,
        is_correct: bool,
        reward_win: int,
        reward_loss: int,
    ) -> tuple[bool, int, int, int, int]:
        st = normalize_stimulus_type(stimulus_type)
        pending_before = int(self.pending_rewards.get(st, 0))

        if reward_due:
            self.pending_rewards[st] = pending_before + 1
            self.block_reward_due[st] = self.block_reward_due.get(st, 0) + 1

        reward_delivered = False
        reward_delta = int(reward_loss)
        if is_correct and self.pending_rewards[st] > 0:
            self.pending_rewards[st] -= 1
            reward_delta = int(reward_win)
            reward_delivered = True
            self.block_reward_delivered[st] = self.block_reward_delivered.get(st, 0) + 1

        self.cumulative_reward += int(reward_delta)
        pending_after = int(self.pending_rewards[st])
        return reward_delivered, reward_delta, self.cumulative_reward, pending_before, pending_after


def normalize_stimulus_type(value: Any) -> str:
    token = str(value).strip().lower()
    if token in {"short", "s", "left"}:
        return "short"
    if token in {"long", "l", "right"}:
        return "long"
    raise ValueError(f"Unsupported stimulus type: {value!r}")


def resolve_counterbalance(subject_id: int, short_key: str = "f", long_key: str = "j") -> CounterbalanceAssignment:
    code = int(subject_id) % 4
    if code % 2:
        short_key, long_key = long_key, short_key
    rich_stimulus = "short" if code in (0, 1) else "long"
    return CounterbalanceAssignment(
        short_key=short_key,
        long_key=long_key,
        rich_stimulus=rich_stimulus,
        counterbalance_id=code,
    )


def get_correct_key(stimulus_type: str, short_key: str, long_key: str) -> str:
    st = normalize_stimulus_type(stimulus_type)
    return short_key if st == "short" else long_key


def generate_prt_schedule(
    block_idx: int,
    n_trials: int,
    seed: int,
    rich_stimulus: str,
    rich_reward_trials: int,
    lean_reward_trials: int,
) -> list[PRTCondition]:
    rich = normalize_stimulus_type(rich_stimulus)
    lean = "long" if rich == "short" else "short"
    if n_trials <= 0 or n_trials % 2 != 0:
        raise ValueError("PRT blocks require an even number of trials so short/long counts stay balanced.")

    if not 0 <= lean_reward_trials <= rich_reward_trials <= n_trials // 2:
        raise ValueError("Invalid rich/lean reward quotas for block size")

    rng = random.Random(int(seed) + int(block_idx) * 10007)
    stimuli = [rich] * (n_trials // 2) + [lean] * (n_trials // 2)
    rng.shuffle(stimuli)

    rich_indices = [idx for idx, stim in enumerate(stimuli) if stim == rich]
    lean_indices = [idx for idx, stim in enumerate(stimuli) if stim == lean]
    rich_due = set(rng.sample(rich_indices, rich_reward_trials))
    lean_due = set(rng.sample(lean_indices, lean_reward_trials))

    schedule: list[PRTCondition] = []
    for trial_idx, stim in enumerate(stimuli, start=1):
        reward_due = (trial_idx - 1) in rich_due or (trial_idx - 1) in lean_due
        reward_role = "rich" if (trial_idx - 1) in rich_due else "lean" if (trial_idx - 1) in lean_due else "none"
        schedule.append(PRTCondition(block_idx, trial_idx, stim, rich, reward_due, reward_role))
    return schedule


def block_schedule(n_trials, condition_labels, *, seed, settings, block_idx):
    """PsyFlow generator for a balanced stimulus order with fixed reward quotas."""
    if list(condition_labels) != ["prt"]:
        raise ValueError("Expected the PRT protocol")
    return generate_prt_schedule(block_idx, n_trials, seed, settings.rich_stimulus,
                                 settings.rich_reward_trials, settings.lean_reward_trials)


def compute_signal_detection_metrics(
    trials: list[dict[str, Any]],
    rich_stimulus: str,
) -> dict[str, float | int | None]:
    trials = [trial for trial in trials if not trial.get("practice")]
    rich = normalize_stimulus_type(rich_stimulus)
    lean = "long" if rich == "short" else "short"

    def _count(stimulus: str, correct: bool) -> int:
        return sum(
            1
            for trial in trials
            if normalize_stimulus_type(trial.get("stimulus_type")) == stimulus
            and bool(trial.get("response_correct", False)) is correct
            and not bool(trial.get("choice_timeout", False))
        )

    rich_correct = _count(rich, True)
    rich_incorrect = _count(rich, False)
    lean_correct = _count(lean, True)
    lean_incorrect = _count(lean, False)
    valid = rich_correct + lean_correct + rich_incorrect + lean_incorrect
    both = (rich_correct + rich_incorrect) > 0 and (lean_correct + lean_incorrect) > 0
    reward_total = sum(int(trial.get("reward_delta", 0) or 0) for trial in trials)
    accuracy = (rich_correct + lean_correct) / valid if valid else None

    log_b = 0.5 * math.log(
        ((rich_correct + 0.5) / (rich_incorrect + 0.5))
        * ((lean_incorrect + 0.5) / (lean_correct + 0.5))
    )
    log_d = 0.5 * math.log(
        ((rich_correct + 0.5) / (rich_incorrect + 0.5))
        * ((lean_correct + 0.5) / (lean_incorrect + 0.5))
    )

    return {
        "rich_correct": rich_correct,
        "rich_incorrect": rich_incorrect,
        "lean_correct": lean_correct,
        "lean_incorrect": lean_incorrect,
        "accuracy": accuracy,
        "reward_total": reward_total,
        "n_valid": valid,
        "n_timeouts": len(trials) - valid,
        "log_b": log_b if both else None,
        "log_d": log_d if both else None,
    }
