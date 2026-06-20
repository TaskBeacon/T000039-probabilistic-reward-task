from __future__ import annotations

from functools import partial
from typing import Any

from psyflow import StimUnit, next_trial_id, set_trial_context

from .utils import RewardTracker, get_correct_key, get_fallback_response_key, make_trial_rng, normalize_stimulus_type


def _add_face_base(unit: StimUnit, stim_bank: Any) -> StimUnit:
    return (
        unit.add_stim(stim_bank.get("face_outline"))
        .add_stim(stim_bank.get("eye_left"))
        .add_stim(stim_bank.get("eye_right"))
    )


def _add_face_with_mouth(unit: StimUnit, stim_bank: Any, stimulus_type: str) -> StimUnit:
    unit = _add_face_base(unit, stim_bank)
    mouth_id = "mouth_short" if normalize_stimulus_type(stimulus_type) == "short" else "mouth_long"
    return unit.add_stim(stim_bank.get(mouth_id))


def _show_face_phase(
    unit: StimUnit,
    stim_bank: Any,
    stimulus_type: str | None,
    with_mouth: bool,
    *,
    duration: float,
    onset_trigger: Any,
    trial_data: dict[str, Any],
) -> StimUnit:
    if with_mouth:
        unit = _add_face_with_mouth(unit, stim_bank, stimulus_type or "short")
    else:
        unit = _add_face_base(unit, stim_bank)
    return unit.show(duration=duration, onset_trigger=onset_trigger).to_dict(trial_data)


def run_trial(
    win,
    kb,
    settings,
    condition,
    stim_bank,
    reward_tracker: RewardTracker | None,
    trigger_runtime,
    block_id=None,
    block_idx=None,
    practice: bool = False,
    practice_index: int | None = None,
):
    """Run one probabilistic reward task trial."""

    trial_id = next_trial_id()
    stimulus_type = normalize_stimulus_type(condition.get("stimulus_type", "short"))
    rich_stimulus = normalize_stimulus_type(condition.get("rich_stimulus", getattr(settings, "rich_stimulus", "short")))
    reward_due = bool(condition.get("reward_due", False))
    trial_kind = "practice" if practice else "experimental"

    if practice:
        fixation_phase = "practice_fixation"
        preview_phase = "practice_face_preview"
        flash_phase = "practice_mouth_flash"
        response_phase = "practice_response"
        feedback_phase = "practice_feedback"
        iti_phase = "practice_iti"
    else:
        fixation_phase = "exp_fixation"
        preview_phase = "exp_face_preview"
        flash_phase = "exp_mouth_flash"
        response_phase = "exp_response"
        feedback_phase = "exp_feedback"
        iti_phase = "exp_iti"

    short_key = str(getattr(settings, "short_key", "f"))
    long_key = str(getattr(settings, "long_key", "j"))
    reward_win_val = int(getattr(settings, "reward_win", 5))
    reward_loss_val = int(getattr(settings, "reward_loss", 0))
    response_duration = float(getattr(settings, "response_timeout_sec", 2.5))
    face_fix_dur = float(getattr(settings, "pre_face_duration", 0.5))
    mouth_flash_dur = float(getattr(settings, "mouth_flash_duration", 0.1))
    reward_feedback_dur = float(getattr(settings, "reward_feedback_duration", 1.75))
    practice_feedback_dur = float(getattr(settings, "practice_feedback_duration", 1.75))
    iti_dur = float(getattr(settings, "iti_duration", 0.5))

    correct_key = get_correct_key(stimulus_type, short_key=short_key, long_key=long_key)
    condition_id = f"{stimulus_type}_{'rich' if stimulus_type == rich_stimulus else 'lean'}_{'due' if reward_due else 'standard'}"
    trial_data: dict[str, Any] = {
        "trial_id": trial_id,
        "block_id": block_id,
        "block_idx": block_idx,
        "trial_kind": trial_kind,
        "practice": practice,
        "practice_index": practice_index,
        "condition_id": condition_id,
        "stimulus_type": stimulus_type,
        "rich_stimulus": rich_stimulus,
        "reward_due": reward_due,
        "correct_key": correct_key,
        "short_key": short_key,
        "long_key": long_key,
    }

    make_unit = partial(StimUnit, win=win, kb=kb, runtime=trigger_runtime)

    # Phase 1: fixation
    fixation = make_unit(unit_label=fixation_phase).add_stim(stim_bank.get("fixation"))
    set_trial_context(
        fixation,
        trial_id=trial_id,
        phase=fixation_phase,
        deadline_s=face_fix_dur,
        valid_keys=[],
        block_id=block_id,
        condition_id=condition_id,
        task_factors={
            "stage": fixation_phase,
            "practice": practice,
            "stimulus_type": stimulus_type,
            "rich_stimulus": rich_stimulus,
            "reward_due": reward_due,
            "block_idx": block_idx,
        },
        stim_id="fixation",
    )
    fixation.show(
        duration=face_fix_dur,
        onset_trigger=settings.triggers.get("pre_face_onset"),
    ).to_dict(trial_data)

    # Phase 2: face preview
    preview = (
        make_unit(unit_label=preview_phase)
        .add_stim(stim_bank.get("face_outline"))
        .add_stim(stim_bank.get("eye_left"))
        .add_stim(stim_bank.get("eye_right"))
    )
    set_trial_context(
        preview,
        trial_id=trial_id,
        phase=preview_phase,
        deadline_s=face_fix_dur,
        valid_keys=[],
        block_id=block_id,
        condition_id=condition_id,
        task_factors={
            "stage": preview_phase,
            "practice": practice,
            "stimulus_type": stimulus_type,
            "rich_stimulus": rich_stimulus,
            "reward_due": reward_due,
            "block_idx": block_idx,
        },
        stim_id="face_outline+eye_left+eye_right",
    )
    preview.show(duration=face_fix_dur, onset_trigger=settings.triggers.get("face_preview_onset")).to_dict(trial_data)

    # Phase 3: mouth flash
    flash = (
        make_unit(unit_label=flash_phase)
        .add_stim(stim_bank.get("face_outline"))
        .add_stim(stim_bank.get("eye_left"))
        .add_stim(stim_bank.get("eye_right"))
        .add_stim(stim_bank.get("mouth_short" if stimulus_type == "short" else "mouth_long"))
    )
    set_trial_context(
        flash,
        trial_id=trial_id,
        phase=flash_phase,
        deadline_s=mouth_flash_dur,
        valid_keys=[],
        block_id=block_id,
        condition_id=condition_id,
        task_factors={
            "stage": flash_phase,
            "practice": practice,
            "stimulus_type": stimulus_type,
            "rich_stimulus": rich_stimulus,
            "reward_due": reward_due,
            "block_idx": block_idx,
        },
        stim_id=(
            "face_outline+eye_left+eye_right+mouth_short"
            if stimulus_type == "short"
            else "face_outline+eye_left+eye_right+mouth_long"
        ),
    )
    flash.show(duration=mouth_flash_dur, onset_trigger=settings.triggers.get("mouth_flash_onset")).to_dict(trial_data)

    # Phase 4: response window
    response = (
        make_unit(unit_label=response_phase)
        .add_stim(stim_bank.get("face_outline"))
        .add_stim(stim_bank.get("eye_left"))
        .add_stim(stim_bank.get("eye_right"))
    )
    set_trial_context(
        response,
        trial_id=trial_id,
        phase=response_phase,
        deadline_s=response_duration,
        valid_keys=[short_key, long_key],
        block_id=block_id,
        condition_id=condition_id,
        task_factors={
            "stage": response_phase,
            "practice": practice,
            "stimulus_type": stimulus_type,
            "rich_stimulus": rich_stimulus,
            "reward_due": reward_due,
            "block_idx": block_idx,
            "correct_key": correct_key,
        },
        stim_id="face_outline+eye_left+eye_right",
    )
    response.capture_response(
        keys=[short_key, long_key],
        correct_keys=[short_key, long_key],
        duration=response_duration,
        onset_trigger=settings.triggers.get("response_onset"),
        response_trigger={
            short_key: settings.triggers.get("short_response"),
            long_key: settings.triggers.get("long_response"),
        },
        timeout_trigger=settings.triggers.get("response_timeout"),
    )

    raw_resp_key = response.get_state("response", None)
    choice_timeout = raw_resp_key not in (short_key, long_key)
    resp_key = raw_resp_key
    if choice_timeout:
        resp_key = get_fallback_response_key(
            policy=str(getattr(settings, "no_response_policy", "random")),
            short_key=short_key,
            long_key=long_key,
            rng=make_trial_rng(settings, trial_id, block_idx, "timeout_fallback"),
        )

    choice_correct = (not choice_timeout) and resp_key == correct_key
    rt = response.get_state("rt", None)
    response.set_state(
        response_key=resp_key,
        response_raw_key=raw_resp_key,
        response_correct=choice_correct,
        choice_timeout=choice_timeout,
        choice_forced=choice_timeout,
    ).to_dict(trial_data)

    # Phase 5: outcome feedback
    if practice:
        practice_correct = bool(choice_correct)
        outcome_stim_id = "practice_feedback_correct" if practice_correct else "practice_feedback_incorrect"
        outcome = make_unit(unit_label=feedback_phase).add_stim(stim_bank.get(outcome_stim_id))
        set_trial_context(
            outcome,
            trial_id=trial_id,
            phase=feedback_phase,
            deadline_s=practice_feedback_dur,
            valid_keys=[],
            block_id=block_id,
            condition_id=condition_id,
            task_factors={
                "stage": feedback_phase,
                "practice": True,
                "stimulus_type": stimulus_type,
                "rich_stimulus": rich_stimulus,
                "reward_due": False,
                "block_idx": block_idx,
            },
            stim_id=outcome_stim_id,
        )
        outcome.show(
            duration=practice_feedback_dur,
            onset_trigger=settings.triggers.get("neutral_feedback_onset"),
        ).set_state(
            reward_delivered=False,
            reward_delta=0,
            total_score=reward_tracker.cumulative_reward if reward_tracker is not None else 0,
        ).to_dict(trial_data)
        reward_delivered = False
        reward_delta = 0
        total_score = reward_tracker.cumulative_reward if reward_tracker is not None else 0
        pending_before = 0
        pending_after = 0
    else:
        if reward_tracker is None:
            raise RuntimeError("RewardTracker is required for experimental trials.")
        reward_delivered, reward_delta, total_score, pending_before, pending_after = reward_tracker.update_trial(
            stimulus_type=stimulus_type,
            reward_due=reward_due,
            is_correct=choice_correct,
            reward_win=reward_win_val,
            reward_loss=reward_loss_val,
        )
        if reward_delivered:
            outcome_stim = stim_bank.get_and_format(
                "reward_feedback",
                reward_delta=reward_delta,
                total_score=total_score,
            )
            outcome_trigger = settings.triggers.get("reward_feedback_onset")
            outcome_stim_id = "reward_feedback"
        else:
            outcome_stim = stim_bank.get("fixation")
            outcome_trigger = settings.triggers.get("neutral_feedback_onset")
            outcome_stim_id = "fixation"

        outcome = make_unit(unit_label=feedback_phase).add_stim(outcome_stim)
        set_trial_context(
            outcome,
            trial_id=trial_id,
            phase=feedback_phase,
            deadline_s=reward_feedback_dur,
            valid_keys=[],
            block_id=block_id,
            condition_id=condition_id,
            task_factors={
                "stage": feedback_phase,
                "practice": False,
                "stimulus_type": stimulus_type,
                "rich_stimulus": rich_stimulus,
                "reward_due": reward_due,
                "block_idx": block_idx,
                "pending_before": pending_before,
                "pending_after": pending_after,
            },
            stim_id=outcome_stim_id,
        )
        outcome.show(
            duration=reward_feedback_dur,
            onset_trigger=outcome_trigger,
        ).set_state(
            reward_delivered=reward_delivered,
            reward_delta=reward_delta,
            total_score=total_score,
            pending_before=pending_before,
            pending_after=pending_after,
        ).to_dict(trial_data)

    # Phase 6: ITI
    iti = make_unit(unit_label=iti_phase).add_stim(stim_bank.get("fixation"))
    set_trial_context(
        iti,
        trial_id=trial_id,
        phase=iti_phase,
        deadline_s=iti_dur,
        valid_keys=[],
        block_id=block_id,
        condition_id=condition_id,
        task_factors={
            "stage": iti_phase,
            "practice": practice,
            "stimulus_type": stimulus_type,
            "rich_stimulus": rich_stimulus,
            "reward_due": reward_due,
            "block_idx": block_idx,
        },
        stim_id="fixation",
    )
    iti.show(
        duration=iti_dur,
        onset_trigger=settings.triggers.get("iti_onset"),
    ).to_dict(trial_data)

    trial_data.update(
        {
            "response_key": resp_key,
            "response_raw_key": raw_resp_key,
            "response_correct": choice_correct,
            "choice_timeout": choice_timeout,
            "choice_forced": choice_timeout,
            "choice_rt": rt,
            "reward_delivered": reward_delivered,
            "reward_delta": reward_delta,
            "total_score": total_score,
            "pending_before": pending_before,
            "pending_after": pending_after,
            "correct_key": correct_key,
        }
    )
    return trial_data
