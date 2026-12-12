from pathlib import Path
from random import Random
from types import SimpleNamespace

import pytest
import yaml
from psyflow import BlockUnit, TaskSettings
from responders.task_sampler import TaskSamplerResponder
from src.utils import (
    RewardTracker, block_schedule, compute_signal_detection_metrics,
    generate_prt_schedule, resolve_counterbalance,
)


def test_balanced_seeded_profiles_and_geometry():
    for config in (Path(__file__).resolve().parents[1] / "config").glob("*.yaml"):
        data = yaml.safe_load(config.read_text(encoding="utf8"))
        for kind, width in (("short", 41), ("long", 47)):
            mouth = data["stimuli"]["mouth_" + kind]
            assert (mouth["width"], mouth["height"], mouth["pos"]) == (width, 4, [0, -30])
        settings = TaskSettings.from_dict(data["task"])
        settings.rich_stimulus = "short"
        for idx in range(settings.total_blocks):
            block = BlockUnit(block_id=str(idx), block_idx=idx, settings=settings, window=None, keyboard=None)
            block.generate_conditions(func=block_schedule, settings=settings, block_idx=idx)
            block.logging_block_info()  # must work with hashable conditions
            rows = block.conditions
            assert len(set(rows)) == settings.trials_per_block
            assert sum(r.stimulus_type == "short" for r in rows) == len(rows) // 2
            assert sum(r.reward_role == "rich" for r in rows) == settings.rich_reward_trials
            assert sum(r.reward_role == "lean" for r in rows) == settings.lean_reward_trials
            assert settings.rich_reward_trials == 3 * settings.lean_reward_trials
            if idx == 0 and len(rows) == 100:
                seq = "".join(("R" if r.reward_due else "r") if r.stimulus_type == "short"
                              else ("L" if r.reward_due else "l") for r in rows)
                assert seq == "RRrlllrlllllllRllRrrRllllrlLrrRllrrlRrRlllRRRrlRrLrlrRRlRLRlLLlRlRrRrlRllllRRllRRLRrRLLRlLRrrlRRLllr"
    with pytest.raises(ValueError):
        generate_prt_schedule(0, 12, 39039, "short", 30, 10)


def test_deferred_opportunities_and_block_reset():
    tracker = RewardTracker()
    assert tracker.update_trial("short", True, False, 5, 0) == (False, 0, 0, 0, 1)
    assert tracker.update_trial("long", False, True, 5, 0) == (False, 0, 0, 0, 0)
    assert tracker.update_trial("short", True, True, 5, 0) == (True, 5, 5, 1, 1)
    assert tracker.update_trial("short", False, True, 5, 0) == (True, 5, 10, 1, 0)
    tracker.update_trial("long", True, False, 5, 0)
    tracker.begin_block()
    assert tracker.update_trial("long", False, True, 5, 0) == (False, 0, 10, 0, 0)


def test_metrics_exclude_practice_and_omissions():
    rows = [{"practice": True}, {"stimulus_type": "long", "choice_timeout": True}]
    assert compute_signal_detection_metrics(rows, "short")["accuracy"] is None
    rows += [{"stimulus_type": "short", "response_correct": True, "reward_delta": 5},
             {"stimulus_type": "long", "response_correct": False}]
    metrics = compute_signal_detection_metrics(rows, "short")
    assert metrics["reward_total"] == 5 and metrics["n_valid"] == 2 and metrics["n_timeouts"] == 1
    assert metrics["accuracy"] == 0.5 and metrics["log_b"] > 0 and metrics["log_d"] == 0


def test_sampler_obeys_counterbalanced_keys():
    sampler = TaskSamplerResponder(evidence_strength=60)
    sampler.start_session(None, Random(1))
    for subject in range(100, 104):
        b = resolve_counterbalance(subject)
        assert b.short_key == ("j" if subject % 2 else "f")
        assert b.rich_stimulus == ("short" if subject % 4 < 2 else "long")
        for stimulus in ("short", "long"):
            obs = SimpleNamespace(valid_keys=["f", "j"], phase="exp_response",
                                  task_factors={**vars(b), "stimulus_type": stimulus})
            assert sampler.act(obs).key == getattr(b, stimulus + "_key")
