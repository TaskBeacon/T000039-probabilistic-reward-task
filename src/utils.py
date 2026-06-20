from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Any, Optional
from psyflow.sim.rng import stable_int_hash


@dataclass(frozen=True)
class CounterbalanceAssignment:
    short_key: str
    long_key: str
    rich_stimulus: str
    counterbalance_id: int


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


def resolve_counterbalance(subject_id: int) -> CounterbalanceAssignment:
    code = int(subject_id) % 4
    if code in (0, 2):
        short_key = "f"
        long_key = "j"
    else:
        short_key = "j"
        long_key = "f"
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


def get_fallback_response_key(
    policy: str,
    short_key: str,
    long_key: str,
    rng: Optional[random.Random] = None,
) -> str:
    policy = str(policy).lower().strip()
    if policy in {"short", "left", "f"}:
        return short_key
    if policy in {"long", "right", "j"}:
        return long_key

    if rng is None:
        raise ValueError("get_fallback_response_key requires a seeded rng for random fallback")
    _rng = rng
    return short_key if _rng.random() < 0.5 else long_key


def make_trial_rng(settings: Any, trial_id: int | str, block_idx: int | None, salt: str) -> random.Random:
    base_seed = int(getattr(settings, "overall_seed", 0) or 0)
    rng_seed = stable_int_hash(base_seed, block_idx if block_idx is not None else 0, trial_id, salt)
    return random.Random(int(rng_seed))


def generate_prt_schedule(
    block_idx: int,
    n_trials: int,
    seed: int,
    rich_stimulus: str,
    rich_reward_trials: int,
    lean_reward_trials: int,
) -> list[dict[str, Any]]:
    rich = normalize_stimulus_type(rich_stimulus)
    lean = "long" if rich == "short" else "short"
    n_trials = int(n_trials)
    if n_trials % 2 != 0:
        raise ValueError("PRT blocks require an even number of trials so short/long counts stay balanced.")

    rng = random.Random(int(seed) + int(block_idx) * 10007)
    stimuli = [rich] * (n_trials // 2) + [lean] * (n_trials // 2)
    rng.shuffle(stimuli)

    rich_indices = [idx for idx, stim in enumerate(stimuli) if stim == rich]
    lean_indices = [idx for idx, stim in enumerate(stimuli) if stim == lean]
    rich_due = set(rng.sample(rich_indices, min(int(rich_reward_trials), len(rich_indices))))
    lean_due = set(rng.sample(lean_indices, min(int(lean_reward_trials), len(lean_indices))))

    schedule: list[dict[str, Any]] = []
    for trial_idx, stim in enumerate(stimuli, start=1):
        reward_due = (trial_idx - 1) in rich_due or (trial_idx - 1) in lean_due
        reward_role = "rich" if (trial_idx - 1) in rich_due else "lean" if (trial_idx - 1) in lean_due else "none"
        schedule.append(
            {
                "block_idx": int(block_idx),
                "trial_idx": trial_idx,
                "stimulus_type": stim,
                "rich_stimulus": rich,
                "reward_due": reward_due,
                "reward_role": reward_role,
            }
        )

    return schedule


def compute_signal_detection_metrics(
    trials: list[dict[str, Any]],
    rich_stimulus: str,
) -> dict[str, float | int]:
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
    total = max(1, len(trials))
    reward_total = sum(int(trial.get("reward_delta", 0) or 0) for trial in trials)
    accuracy = sum(1 for trial in trials if bool(trial.get("response_correct", False))) / total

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
        "log_b": log_b,
        "log_d": log_d,
    }
