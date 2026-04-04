from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import math

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


@dataclass
class TaskSamplerResponder:
    """Sampler for the probabilistic reward task."""

    short_key: str = "f"
    long_key: str = "j"
    space_key: str = "space"
    evidence_strength: float = 1.15
    reward_bias: float = 0.28
    rt_mean_s: float = 0.44
    rt_sd_s: float = 0.08
    rt_min_s: float = 0.15

    def __post_init__(self) -> None:
        self._rng: Any = None
        self.evidence_strength = float(self.evidence_strength)
        self.reward_bias = float(self.reward_bias)
        self.rt_mean_s = float(self.rt_mean_s)
        self.rt_sd_s = max(1e-6, float(self.rt_sd_s))
        self.rt_min_s = max(0.0, float(self.rt_min_s))

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def end_session(self) -> None:
        self._rng = None

    def on_feedback(self, fb: Feedback) -> None:
        return None

    def _normal(self, mean: float, sd: float) -> float:
        rng = self._rng
        if hasattr(rng, "normal"):
            return float(rng.normal(mean, sd))
        return float(rng.gauss(mean, sd))

    def _random(self) -> float:
        rng = self._rng
        if hasattr(rng, "random"):
            return float(rng.random())
        return 0.5

    def _sigmoid(self, value: float) -> float:
        value = max(-60.0, min(60.0, float(value)))
        return 1.0 / (1.0 + math.exp(-value))

    def act(self, obs: Observation) -> Action:
        valid_keys = list(obs.valid_keys or [])
        if not valid_keys:
            return Action(key=None, rt_s=None, meta={"source": "prt_sampler", "reason": "no_valid_keys"})

        rng = self._rng
        if rng is None:
            return Action(key=None, rt_s=None, meta={"source": "prt_sampler", "reason": "rng_missing"})

        rt = max(self.rt_min_s, self._normal(self.rt_mean_s, self.rt_sd_s))
        factors = dict(obs.task_factors or {})
        phase = str(obs.phase or factors.get("stage") or "").strip().lower()

        if phase in {"instruction", "instructions", "practice_block_break", "block_break", "good_bye"}:
            key = self.space_key if self.space_key in valid_keys else valid_keys[0]
            return Action(key=key, rt_s=rt, meta={"source": "prt_sampler", "phase": phase, "kind": "continue"})

        if phase.endswith("fixation") or phase.endswith("face_preview") or phase.endswith("mouth_flash") or phase.endswith("feedback") or phase.endswith("iti"):
            key = self.space_key if self.space_key in valid_keys else valid_keys[0]
            return Action(key=key, rt_s=rt, meta={"source": "prt_sampler", "phase": phase, "kind": "wait"})

        if phase.endswith("response"):
            stimulus_type = str(factors.get("stimulus_type", "short")).lower().strip()
            rich_stimulus = str(factors.get("rich_stimulus", "short")).lower().strip()
            stimulus_sign = 1.0 if stimulus_type == "short" else -1.0
            bias_sign = 1.0 if rich_stimulus == "short" else -1.0
            prob_short = self._sigmoid(self.evidence_strength * stimulus_sign + self.reward_bias * bias_sign)
            choose_short = self._random() < prob_short
            preferred = self.short_key if choose_short else self.long_key
            if preferred not in valid_keys:
                preferred = valid_keys[0]
            return Action(
                key=preferred,
                rt_s=rt,
                meta={
                    "source": "prt_sampler",
                    "policy": "biased_signal_detection",
                    "stimulus_type": stimulus_type,
                    "rich_stimulus": rich_stimulus,
                    "prob_short": prob_short,
                },
            )

        key = self.space_key if self.space_key in valid_keys else valid_keys[0]
        return Action(key=key, rt_s=rt, meta={"source": "prt_sampler", "phase": phase, "kind": "fallback"})
