"""Tests for the 6-tier progressive 6502/WozMon challenge ladder."""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path

import pytest

from neural1 import cli
from neural1.assembler import LessonAssembler
from neural1.challenges import (
    CHALLENGES,
    L4_BUGGY_ROUTINE,
    evaluate_challenge,
    list_challenges,
    run_challenge,
)
from neural1.core import GenerationResult, ModelRecord, Neural1Error
from neural1.world import VirtualApple1World


def _assemble(source: str, *, origin: int = 0x0200) -> bytes:
    result = LessonAssembler().assemble(source, origin=origin)
    assert not result.diagnostics, f"assembly failed: {result.diagnostics}"
    return result.payload


def _deposit_lines(address: int, payload: bytes, *, chunk: int = 16) -> str:
    lines = []
    for offset in range(0, len(payload), chunk):
        part = payload[offset : offset + chunk]
        lines.append(f"{address + offset:04X}: " + " ".join(f"{byte:02X}" for byte in part))
    return "\n".join(lines)


class _AgentScriptProvider:
    def __init__(self, scripts: Mapping[str, list[str]]) -> None:
        self._scripts = {key: list(value) for key, value in scripts.items()}
        self._indices: dict[str, int] = {}
        self.prompts: list[tuple[str, str]] = []

    @property
    def record(self) -> ModelRecord:
        return ModelRecord(provider="fake-script", family="test-fixture", name="script-v1", version="1")

    def generate(self, prompt: str, *, agent_id: str, seed: int) -> GenerationResult:
        self.prompts.append((agent_id, prompt))
        idx = self._indices.get(agent_id, 0)
        self._indices[agent_id] = idx + 1
        values = self._scripts.get(agent_id, [])
        text = values[idx] if idx < len(values) else ""
        return GenerationResult(text=text, provider_metadata={"agent_id": agent_id, "seed": seed})


def _reference_l1() -> bytes:
    return _assemble(
        """
        LDA #$48
        JSR $FFEF
        LDA #$49
        JSR $FFEF
        LDA #$21
        JSR $FFEF
        JMP $FF1F
        """
    )


def _reference_l2() -> bytes:
    return _assemble(
        """
        LDA #$00
        STA $02F2
        STA $02F3
        LDX #$00
    LOOP:
        CPX $02F0
        BEQ DONE
        CLC
        LDA $02F2
        ADC $0300,X
        STA $02F2
        BCC NEXT
        INC $02F3
    NEXT:
        INX
        JMP LOOP
    DONE:
        JMP $FF1F
        """
    )


def _reference_l3() -> bytes:
    return _assemble(
        """
        LDA $0300
        STA $02F1
        LDA #$00
        STA $02F2
        LDX #$01
    LOOP:
        CPX $02F0
        BEQ DONE
        LDA $0300,X
        CMP $02F1
        BCC SKIP
        BEQ SKIP
        STA $02F1
        STX $02F2
    SKIP:
        INX
        JMP LOOP
    DONE:
        JMP $FF1F
        """
    )


def _reference_l5() -> bytes:
    return _assemble(
        """
        LDA $02F0
        LSR A
        LSR A
        LSR A
        LSR A
        JSR PRINT_NIB
        LDA $02F0
        AND #$0F
        JSR PRINT_NIB
        JMP $FF1F
    PRINT_NIB:
        CMP #$0A
        BCC DIGIT
        CLC
        ADC #$37
        JMP EMIT
    DIGIT:
        CLC
        ADC #$30
    EMIT:
        JSR $FFEF
        RTS
        """
    )


def _reference_l6_agent_a() -> bytes:
    return _assemble(
        """
        LDA $02F0
        EOR #$20
        STA $0300
        LDA #$A5
        STA $0301
        JMP $0280
        """,
        origin=0x0200,
    )


def _reference_l6_agent_b() -> bytes:
    return _assemble(
        """
        LDA $0301
        CMP #$A5
        BEQ OK
        BRK
    OK:
        LDA $0300
        EOR #$20
        JSR $FFEF
        JMP $FF1F
        """,
        origin=0x0280,
    )


def test_catalog_has_six_progressive_tiers_without_solution_bytes() -> None:
    listing = list_challenges()
    assert [item["tier"] for item in listing] == [1, 2, 3, 4, 5, 6]
    assert [item["challenge_id"] for item in listing] == [
        "L1-echo-string",
        "L2-ram-sum",
        "L3-find-max",
        "L4-repair-broken-counter",
        "L5-hex-byte-printer",
        "L6-ram-relay",
    ]
    # None of the prompts should contain a pre-built deposit example.
    for spec in CHALLENGES:
        for prompt in spec.prompts.values():
            assert "0400:" not in prompt
            assert "0200: A9" not in prompt


@pytest.mark.parametrize(
    ("challenge_id", "scripts"),
    [
        ("L1-echo-string", {"AGENT-A": [_deposit_lines(0x0200, _reference_l1())]}),
        ("L2-ram-sum", {"AGENT-A": [_deposit_lines(0x0200, _reference_l2())]}),
        ("L3-find-max", {"AGENT-A": [_deposit_lines(0x0200, _reference_l3())]}),
        ("L4-repair-broken-counter", {"AGENT-A": ["0200.0216", "020C: 01\n020E: 80"]}),
        ("L5-hex-byte-printer", {"AGENT-A": [_deposit_lines(0x0200, _reference_l5())]}),
        (
            "L6-ram-relay",
            {
                "AGENT-A": [_deposit_lines(0x0200, _reference_l6_agent_a())],
                "AGENT-B": ["0200.021F\n" + _deposit_lines(0x0280, _reference_l6_agent_b())],
            },
        ),
    ],
)
def test_all_six_reference_solutions_pass_public_and_hidden_cases(
    challenge_id: str,
    scripts: dict[str, list[str]],
) -> None:
    provider = _AgentScriptProvider(scripts)
    result = run_challenge(challenge_id, provider, max_turns=4, seed=7)
    assert result.passed
    assert result.public_passed
    assert result.hidden_passed
    assert result.serial_opened is False
    assert result.target == "VIRTUAL"
    assert result.evaluation.passed_cases == result.evaluation.total_cases


def test_l2_hardcoded_public_answer_fails_hidden_cases() -> None:
    hardcoded = _assemble(
        """
        LDA #$3C
        STA $02F2
        LDA #$00
        STA $02F3
        JMP $FF1F
        """
    )
    result = run_challenge("L2-ram-sum", _AgentScriptProvider({"AGENT-A": [_deposit_lines(0x0200, hardcoded)]}), max_turns=1)
    assert result.public_passed
    assert not result.hidden_passed
    assert not result.passed


def test_l3_signed_comparison_bug_fails_unsigned_hidden_cases() -> None:
    # Uses BPL/BMI (signed) instead of BCS/BCC (unsigned); passes small positive public test.
    buggy_signed = _assemble(
        """
        LDA $0300
        STA $02F1
        LDA #$00
        STA $02F2
        LDX #$01
    LOOP:
        CPX $02F0
        BEQ DONE
        LDA $0300,X
        SEC
        SBC $02F1
        BMI SKIP
        LDA $0300,X
        STA $02F1
        STX $02F2
    SKIP:
        INX
        JMP LOOP
    DONE:
        JMP $FF1F
        """
    )
    result = run_challenge("L3-find-max", _AgentScriptProvider({"AGENT-A": [_deposit_lines(0x0200, buggy_signed)]}), max_turns=1)
    assert result.public_passed
    assert not result.hidden_passed
    assert not result.passed


def test_l4_preloaded_buggy_routine_fails_and_feedback_never_leaks_hidden_cases() -> None:
    world = VirtualApple1World()
    world.host_write(0x0200, L4_BUGGY_ROUTINE)
    before = evaluate_challenge("L4-repair-broken-counter", world, include_hidden=True)
    assert not before.passed
    assert not before.public_passed
    assert not before.hidden_passed

    provider = _AgentScriptProvider({"AGENT-A": ["0200.0216", "0200.0216"]})
    result = run_challenge("L4-repair-broken-counter", provider, max_turns=2)
    assert not result.passed
    second_prompt = provider.prompts[1][1]
    assert "PUBLIC TEST three-bytes: FAIL" in second_prompt
    assert "$0380" in second_prompt
    assert "TRACE:" in second_prompt
    assert "wrap-ff" not in second_prompt
    assert "five-bytes" not in second_prompt


def test_l5_rejects_external_ram_access_outside_256_byte_window() -> None:
    escapes = _assemble(
        """
        LDA $02F0
        STA $0300
        JMP $FF1F
        """
    )
    result = run_challenge("L5-hex-byte-printer", _AgentScriptProvider({"AGENT-A": [_deposit_lines(0x0200, escapes)]}), max_turns=1)
    assert not result.passed
    assert all(case.stop_reason == "EXECUTION_MEMORY_POLICY" for case in result.evaluation.case_results)


def test_l6_isolates_private_agent_histories_and_requires_ready_marker() -> None:
    bad_agent_a = _assemble(
        """
        LDA $02F0
        EOR #$20
        STA $0300
        LDA #$00
        STA $0301
        JMP $0280
        """,
        origin=0x0200,
    )
    provider = _AgentScriptProvider(
        {
            "AGENT-A": [_deposit_lines(0x0200, bad_agent_a), "0200.0204"],
            "AGENT-B": [_deposit_lines(0x0280, _reference_l6_agent_b()), "0280.028F"],
        }
    )
    result = run_challenge("L6-ram-relay", provider, max_turns=2)
    assert not result.passed
    agent_b_second_prompt = [prompt for agent, prompt in provider.prompts if agent == "AGENT-B"][1]
    # Agent A's private deposit output must never appear in Agent B's prompt.
    assert "0200: AD F0 02" not in agent_b_second_prompt
    assert "0280:" in agent_b_second_prompt


def test_unknown_challenge_rejected() -> None:
    with pytest.raises(Neural1Error, match="unknown challenge"):
        evaluate_challenge("L99-nonexistent", VirtualApple1World())


def test_cli_list_and_run_challenge_fake_script(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["list-challenges"]) == 0
    listing = json.loads(capsys.readouterr().out)
    assert len(listing) == 6

    script = tmp_path / "l1.json"
    script.write_text(json.dumps([_deposit_lines(0x0200, _reference_l1())]), encoding="utf-8")
    out = tmp_path / "l1-result.json"
    assert cli.main(["run-challenge", "L1-echo-string", "--fake-script", str(script), "--output", str(out)]) == 0
    stdout_payload = json.loads(capsys.readouterr().out)
    file_payload = json.loads(out.read_text(encoding="utf-8"))
    assert stdout_payload == file_payload
    assert stdout_payload["passed"] is True
    assert stdout_payload["serial_opened"] is False
