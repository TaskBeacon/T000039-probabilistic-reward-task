from contextlib import nullcontext
from functools import partial
from pathlib import Path

import pandas as pd
from psychopy import core

from psyflow import (
    BlockUnit,
    StimBank,
    StimUnit,
    SubInfo,
    TaskRunOptions,
    TaskSettings,
    context_from_config,
    initialize_exp,
    initialize_triggers,
    load_config,
    parse_task_run_options,
    runtime_context,
    set_trial_context,
)

from src import (
    RewardTracker,
    compute_signal_detection_metrics,
    generate_prt_schedule,
    resolve_counterbalance,
    run_trial,
)

MODES = ("human", "qa", "sim")
DEFAULT_CONFIG_BY_MODE = {
    "human": "config/config.yaml",
    "qa": "config/config_qa.yaml",
    "sim": "config/config_scripted_sim.yaml",
}


def _coerce_subject_id(value: object) -> int:
    digits = "".join(ch for ch in str(value) if ch.isdigit())
    return int(digits) if digits else 101


def _make_practice_conditions(settings: TaskSettings) -> list[dict[str, object]]:
    practice_trials = int(getattr(settings, "practice_trials", 2))
    stimulus_cycle = ["short", "long"]
    out: list[dict[str, object]] = []
    for idx in range(practice_trials):
        stim = stimulus_cycle[idx % len(stimulus_cycle)]
        out.append(
            {
                "block_idx": -1,
                "trial_idx": idx + 1,
                "stimulus_type": stim,
                "rich_stimulus": getattr(settings, "rich_stimulus", "short"),
                "reward_due": False,
                "reward_role": "practice",
            }
        )
    return out


def _break_duration(settings: TaskSettings) -> float:
    return float(getattr(settings, "block_break_duration", 30.0))


def run(options: TaskRunOptions):
    """Run the probabilistic reward task in human/qa/sim mode with one auditable flow."""

    task_root = Path(__file__).resolve().parent
    cfg = load_config(str(options.config_path), extra_keys=["condition_generation"])

    output_dir: Path | None = None
    runtime_scope = nullcontext()
    runtime_ctx = None
    if options.mode in ("qa", "sim"):
        runtime_ctx = context_from_config(task_dir=task_root, config=cfg, mode=options.mode)
        output_dir = runtime_ctx.output_dir
        runtime_scope = runtime_context(runtime_ctx)

    with runtime_scope:
        # 2. Collect subject info
        if options.mode == "qa":
            subject_data = {"subject_id": "101"}
        elif options.mode == "sim":
            participant_id = "101"
            if runtime_ctx is not None and runtime_ctx.session is not None:
                participant_id = str(runtime_ctx.session.participant_id or "101")
            subject_data = {"subject_id": participant_id}
        else:
            subform = SubInfo(cfg["subform_config"])
            subject_data = subform.collect()

        subject_id = _coerce_subject_id(subject_data["subject_id"])

        # 3. Load task settings
        settings = TaskSettings.from_dict(cfg["task_config"])
        if options.mode in ("qa", "sim") and output_dir is not None:
            settings.save_path = str(output_dir)
        settings.add_subinfo(subject_data)

        # Mode-independent counterbalancing and runtime helpers.
        balance = resolve_counterbalance(subject_id)
        settings.short_key = balance.short_key
        settings.long_key = balance.long_key
        settings.rich_stimulus = balance.rich_stimulus
        settings.counterbalance_id = balance.counterbalance_id
        settings.short_key_label = balance.short_key.upper()
        settings.long_key_label = balance.long_key.upper()
        settings.no_response_policy = str(cfg.get("condition_generation_config", {}).get("no_response_policy", "random"))
        settings.practice_trials = int(getattr(settings, "practice_trials", cfg.get("condition_generation_config", {}).get("practice_trials", 2)))
        settings.rich_reward_trials = int(getattr(settings, "rich_reward_trials", cfg.get("condition_generation_config", {}).get("rich_reward_trials", 30)))
        settings.lean_reward_trials = int(getattr(settings, "lean_reward_trials", cfg.get("condition_generation_config", {}).get("lean_reward_trials", 10)))

        # In QA mode, force deterministic artifact locations.
        if options.mode == "qa" and output_dir is not None:
            output_dir.mkdir(parents=True, exist_ok=True)
            settings.res_file = str(output_dir / "qa_trace.csv")
            settings.log_file = str(output_dir / "qa_psychopy.log")
            settings.json_file = str(output_dir / "qa_settings.json")

        # 4. Setup triggers
        settings.triggers = cfg["trigger_config"]
        trigger_runtime = initialize_triggers(mock=True) if options.mode in ("qa", "sim") else initialize_triggers(cfg)

        # 5. Set up window & input
        win, kb = initialize_exp(settings)

        # 6. Setup stimulus bank
        stim_bank = StimBank(win, cfg["stim_config"])
        if getattr(settings, "voice_enabled", False) and options.mode not in ("qa", "sim"):
            stim_bank = stim_bank.convert_to_voice("instruction_text")
        stim_bank = stim_bank.preload_all()

        # 7. Setup tracker
        reward_tracker = RewardTracker()

        trigger_runtime.send(settings.triggers.get("exp_onset"))

        # Instruction
        instr = StimUnit("instruction_text", win, kb, runtime=trigger_runtime).add_stim(
            stim_bank.get_and_format(
                "instruction_text",
                short_key=settings.short_key_label,
                long_key=settings.long_key_label,
                reward_win=int(getattr(settings, "reward_win", 5)),
            )
        )
        set_trial_context(
            instr,
            trial_id="instructions",
            phase="instructions",
            deadline_s=None,
            valid_keys=["space"],
            block_id="instructions",
            condition_id="instructions",
            task_factors={
                "stage": "instructions",
                "practice_trials": int(getattr(settings, "practice_trials", 2)),
                "short_key": settings.short_key,
                "long_key": settings.long_key,
                "rich_stimulus": settings.rich_stimulus,
            },
            stim_id="instruction_text",
        )
        if getattr(settings, "voice_enabled", False) and options.mode not in ("qa", "sim"):
            instr.add_stim(stim_bank.get("instruction_text_voice"))
        instr.wait_and_continue()

        all_data: list[dict[str, object]] = []

        # Practice trials
        practice_conditions = _make_practice_conditions(settings)
        trigger_runtime.send(settings.triggers.get("practice_onset"))
        for practice_idx, condition in enumerate(practice_conditions, start=1):
            trial_data = run_trial(
                win=win,
                kb=kb,
                settings=settings,
                condition=condition,
                stim_bank=stim_bank,
                reward_tracker=None,
                trigger_runtime=trigger_runtime,
                block_id="practice",
                block_idx=-1,
                practice=True,
                practice_index=practice_idx,
            )
            all_data.append(trial_data)
        trigger_runtime.send(settings.triggers.get("practice_end"))

        # Experimental blocks
        for block_i in range(int(settings.total_blocks)):
            reward_tracker.begin_block()
            planned_conditions = generate_prt_schedule(
                block_idx=block_i,
                n_trials=int(settings.trial_per_block),
                seed=int(settings.block_seed[block_i]),
                rich_stimulus=settings.rich_stimulus,
                rich_reward_trials=int(settings.rich_reward_trials),
                lean_reward_trials=int(settings.lean_reward_trials),
            )

            block = (
                BlockUnit(
                    block_id=f"block_{block_i}",
                    block_idx=block_i,
                    settings=settings,
                    window=win,
                    keyboard=kb,
                )
                .add_condition(planned_conditions)
                .on_start(lambda b: trigger_runtime.send(settings.triggers.get("block_onset")))
                .on_end(lambda b: trigger_runtime.send(settings.triggers.get("block_end")))
                .run_trial(
                    partial(
                        run_trial,
                        stim_bank=stim_bank,
                        reward_tracker=reward_tracker,
                        trigger_runtime=trigger_runtime,
                        block_id=f"block_{block_i}",
                        block_idx=block_i,
                        practice=False,
                    )
                )
                .to_dict(all_data)
            )

            block_trials = [trial for trial in block.get_all_data() if not bool(trial.get("practice", False))]
            block_metrics = compute_signal_detection_metrics(block_trials, settings.rich_stimulus)
            print(
                f"[prt] block={block_i + 1} reward={block_metrics['reward_total']} "
                f"log_b={block_metrics['log_b']:.3f} log_d={block_metrics['log_d']:.3f} "
                f"acc={block_metrics['accuracy']:.1%}"
            )

            break_unit = StimUnit("block_break", win, kb, runtime=trigger_runtime).add_stim(
                stim_bank.get_and_format(
                    "block_break",
                    block_num=block_i + 1,
                    total_blocks=settings.total_blocks,
                    break_seconds=int(_break_duration(settings)),
                    total_score=reward_tracker.cumulative_reward,
                )
            )
            set_trial_context(
                break_unit,
                trial_id=f"block_break_{block_i + 1}",
                phase="block_break",
                deadline_s=_break_duration(settings),
                valid_keys=[],
                block_id=f"block_{block_i}",
                condition_id="block_break",
                task_factors={"stage": "block_break", "block_idx": block_i},
                stim_id="block_break",
            )
            break_unit.show(duration=_break_duration(settings)).to_dict({})

        experimental_trials = [trial for trial in all_data if not bool(trial.get("practice", False))]
        final_metrics = compute_signal_detection_metrics(experimental_trials, settings.rich_stimulus)
        final_score = int(final_metrics["reward_total"])

        goodbye = StimUnit("goodbye", win, kb, runtime=trigger_runtime).add_stim(
            stim_bank.get_and_format("good_bye", total_score=final_score)
        )
        set_trial_context(
            goodbye,
            trial_id="goodbye",
            phase="good_bye",
            deadline_s=None,
            valid_keys=["space"],
            block_id="summary",
            condition_id="summary",
            task_factors={"stage": "good_bye", "final_score": final_score},
            stim_id="good_bye",
        )
        goodbye.wait_and_continue(terminate=True)

        trigger_runtime.send(settings.triggers.get("exp_end"))

        df = pd.DataFrame(all_data)
        df.to_csv(settings.res_file, index=False)

        trigger_runtime.close()
        core.quit()


def main() -> None:
    task_root = Path(__file__).resolve().parent
    options = parse_task_run_options(
        task_root=task_root,
        description="Run Probabilistic Reward Task in human/qa/sim mode.",
        default_config_by_mode=DEFAULT_CONFIG_BY_MODE,
        modes=MODES,
    )
    run(options)


if __name__ == "__main__":
    main()
