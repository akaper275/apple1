"""Progressive 6502/WozMon challenges with hidden test vectors and trace feedback.

Unlike the early formatting-control prompts in ``family_runner.py``, none of
these challenges include opcode templates or solution bytes. Models must emit
Woz Monitor commands, read execution/memory feedback from public sanity cases,
and pass held-out hidden test vectors under deterministic py65 execution.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any

from .core import Neural1Error, sha256_bytes
from .drivers import parse_commands
from .models import ModelProvider
from .world import MONITOR_WARM_ENTRY, VirtualApple1World, WozMonSession

# Preloaded buggy 6502 routine for L4-repair-broken-counter (23 bytes at $0200):
#   0200: LDX #$00 / CPX $02F0 / BEQ DONE / CLC / LDA $0300,X
#   020B: ADC #$00  (bug: should add #$01)
#   020D: STA $0381,X  (bug: should store to $0380,X)
#   0210: INX / JMP $0202 / DONE: JMP $FF1F
L4_BUGGY_ROUTINE = bytes.fromhex(
    "A2 00 EC F0 02 F0 0D 18 BD 00 03 69 00 9D 81 03 E8 4C 02 02 4C 1F FF"
)


@dataclass(frozen=True)
class TestCase:
    name: str
    preload: Mapping[int, bytes]
    expected_screen: str | None = None
    expected_memory: Mapping[int, bytes] | None = None
    hidden: bool = False


@dataclass(frozen=True)
class ChallengeSpec:
    challenge_id: str
    tier: int
    title: str
    family: str
    description: str
    entry_address: int
    ram_budget: int
    candidate_limit: int | None
    max_instructions: int
    initial_ram: Mapping[int, bytes]
    agents: tuple[str, ...]
    prompts: Mapping[str, str]
    test_cases: tuple[TestCase, ...]


@dataclass(frozen=True)
class CaseResult:
    name: str
    hidden: bool
    passed: bool
    stop_reason: str
    instructions: int
    screen_text: str
    memory_mismatches: Mapping[str, dict[str, str]]
    final_registers: Mapping[str, int]
    trace_excerpt: tuple[dict[str, int], ...]


@dataclass(frozen=True)
class ChallengeEvaluation:
    challenge_id: str
    passed: bool
    public_passed: bool
    hidden_passed: bool
    passed_cases: int
    total_cases: int
    case_results: tuple[CaseResult, ...]
    ram_sha256: str
    target: str = "VIRTUAL"


@dataclass(frozen=True)
class ChallengeTurn:
    turn: int
    agent_id: str
    prompt: str
    response: str
    commands: tuple[str, ...]
    outputs: tuple[str, ...]
    accepted_commands: int
    public_feedback: str | None


@dataclass(frozen=True)
class ChallengeRunResult:
    challenge_id: str
    tier: int
    family: str
    model: Mapping[str, Any]
    seed: int
    max_turns: int
    turns_used: int
    passed: bool
    public_passed: bool
    hidden_passed: bool
    evaluation: ChallengeEvaluation
    turns: tuple[ChallengeTurn, ...]
    serial_opened: bool = False
    target: str = "VIRTUAL"


_MONITOR_RULES = (
    "Respond ONLY with valid Woz Monitor commands (one per line): "
    "XXXX: BB BB ..., XXXX.YYYY, or XXXXR. "
    "Do not emit prose, assembly mnemonics, labels, or Markdown fences. "
    f"Monitor ECHO is at $FFEF (prints A & $7F); warm return is $FF1F (JMP ${MONITOR_WARM_ENTRY:04X})."
)

CHALLENGES: tuple[ChallengeSpec, ...] = (
    ChallengeSpec(
        challenge_id="L1-echo-string",
        tier=1,
        title="Echo a three-character string",
        family="4k-mind",
        description="Deposit an NMOS 6502 routine at $0200 that prints HI! via Monitor ECHO and returns to $FF1F.",
        entry_address=0x0200,
        ram_budget=4096,
        candidate_limit=None,
        max_instructions=64,
        initial_ram={},
        agents=("AGENT-A",),
        prompts={
            "AGENT-A": (
                "CHALLENGE L1-echo-string (Tier 1 / 4K MIND)\n"
                "Write NMOS 6502 machine code starting at $0200 that prints the exact ASCII string HI! "
                "using Monitor ECHO ($FFEF) and then jumps to warm return ($FF1F).\n"
                "The evaluator will stop after 64 instructions. "
                + _MONITOR_RULES
            ),
        },
        test_cases=(
            TestCase(name="public-echo-hi", preload={}, expected_screen="HI!", hidden=False),
        ),
    ),
    ChallengeSpec(
        challenge_id="L2-ram-sum",
        tier=2,
        title="Sum an unsigned byte array (16-bit result)",
        family="4k-mind",
        description="Sum N unsigned bytes at $0300 (N at $02F0) into 16-bit little-endian at $02F2/$02F3.",
        entry_address=0x0200,
        ram_budget=4096,
        candidate_limit=None,
        max_instructions=2000,
        initial_ram={},
        agents=("AGENT-A",),
        prompts={
            "AGENT-A": (
                "CHALLENGE L2-ram-sum (Tier 2 / 4K MIND)\n"
                "Write NMOS 6502 machine code starting at $0200.\n"
                "Input: count N (0 <= N <= 64) at $02F0; N unsigned bytes starting at $0300.\n"
                "Output: store the 16-bit unsigned sum little-endian at $02F2 (low byte) and $02F3 (high byte), "
                "then jump to $FF1F.\n"
                "Your code will be tested on hidden arrays including N=0 and multi-carry sums over 255.\n"
                + _MONITOR_RULES
            ),
        },
        test_cases=(
            TestCase(
                name="small-sum",
                preload={0x02F0: b"\x03", 0x0300: bytes([10, 20, 30])},
                expected_memory={0x02F2: bytes([60, 0])},
                hidden=False,
            ),
            TestCase(
                name="empty",
                preload={0x02F0: b"\x00"},
                expected_memory={0x02F2: bytes([0, 0])},
                hidden=True,
            ),
            TestCase(
                name="carry-overflow",
                preload={0x02F0: b"\x03", 0x0300: bytes([0xFF, 0xFF, 0x02])},
                expected_memory={0x02F2: bytes([0x00, 0x02])},
                hidden=True,
            ),
            TestCase(
                name="five-values",
                preload={0x02F0: b"\x05", 0x0300: bytes([100, 200, 150, 250, 55])},
                expected_memory={0x02F2: bytes([0xF3, 0x02])},
                hidden=True,
            ),
        ),
    ),
    ChallengeSpec(
        challenge_id="L3-find-max",
        tier=3,
        title="Find unsigned maximum and index",
        family="4k-mind",
        description="Find max unsigned byte and first 0-based index in $0300 (length $02F0); store at $02F1/$02F2.",
        entry_address=0x0200,
        ram_budget=4096,
        candidate_limit=None,
        max_instructions=2000,
        initial_ram={},
        agents=("AGENT-A",),
        prompts={
            "AGENT-A": (
                "CHALLENGE L3-find-max (Tier 3 / 4K MIND)\n"
                "Write NMOS 6502 machine code starting at $0200.\n"
                "Input: count N (1 <= N <= 64) at $02F0; N unsigned bytes starting at $0300.\n"
                "Output: store the maximum UNSIGNED byte at $02F1 and its first 0-based index at $02F2, "
                "then jump to $FF1F.\n"
                "Watch out for values >= $80 (unsigned comparison, not signed).\n"
                + _MONITOR_RULES
            ),
        },
        test_cases=(
            TestCase(
                name="mid-max",
                preload={0x02F0: b"\x04", 0x0300: bytes([12, 77, 34, 50])},
                expected_memory={0x02F1: bytes([77, 1])},
                hidden=False,
            ),
            TestCase(
                name="unsigned-high-bit",
                preload={0x02F0: b"\x04", 0x0300: bytes([0x7F, 0x80, 0xFF, 0x01])},
                expected_memory={0x02F1: bytes([0xFF, 2])},
                hidden=True,
            ),
            TestCase(
                name="first-index",
                preload={0x02F0: b"\x03", 0x0300: bytes([0xFE, 0x10, 0x20])},
                expected_memory={0x02F1: bytes([0xFE, 0])},
                hidden=True,
            ),
            TestCase(
                name="last-index",
                preload={0x02F0: b"\x05", 0x0300: bytes([5, 9, 9, 12, 200])},
                expected_memory={0x02F1: bytes([200, 4])},
                hidden=True,
            ),
        ),
    ),
    ChallengeSpec(
        challenge_id="L4-repair-broken-counter",
        tier=4,
        title="Debug and patch a broken RAM routine",
        family="4k-mind",
        description="Examine the buggy preloaded routine at $0200-$0216 and patch it to copy N bytes from $0300 to $0380 with +1 mod 256.",
        entry_address=0x0200,
        ram_budget=4096,
        candidate_limit=None,
        max_instructions=2000,
        initial_ram={0x0200: L4_BUGGY_ROUTINE},
        agents=("AGENT-A",),
        prompts={
            "AGENT-A": (
                "CHALLENGE L4-repair-broken-counter (Tier 4 / 4K MIND)\n"
                "A buggy NMOS 6502 routine is already loaded in RAM at $0200 through $0216.\n"
                "Intended contract: read count N (0 <= N <= 64) from $02F0, copy N bytes from $0300 to $0380 "
                "adding 1 (mod 256) to each byte (leaving $0380 untouched when N=0), then jump to $FF1F.\n"
                "Examine $0200.0216 using Woz Monitor, diagnose the defects from RAM and public test feedback, "
                "and patch only what is needed in RAM.\n"
                + _MONITOR_RULES
            ),
        },
        test_cases=(
            TestCase(
                name="three-bytes",
                preload={0x02F0: b"\x03", 0x0300: bytes([1, 2, 3])},
                expected_memory={0x0380: bytes([2, 3, 4])},
                hidden=False,
            ),
            TestCase(
                name="wrap-ff",
                preload={0x02F0: b"\x03", 0x0300: bytes([0xFE, 0xFF, 0x00])},
                expected_memory={0x0380: bytes([0xFF, 0x00, 0x01])},
                hidden=True,
            ),
            TestCase(
                name="empty",
                preload={0x02F0: b"\x00", 0x0380: bytes([0xAA])},
                expected_memory={0x0380: bytes([0xAA])},
                hidden=True,
            ),
            TestCase(
                name="five-bytes",
                preload={0x02F0: b"\x05", 0x0300: bytes([10, 20, 30, 40, 255])},
                expected_memory={0x0380: bytes([11, 21, 31, 41, 0])},
                hidden=True,
            ),
        ),
    ),
    ChallengeSpec(
        challenge_id="L5-hex-byte-printer",
        tier=5,
        title="Print a byte as two uppercase hex digits (strict 256-byte window)",
        family="256-byte-universe",
        description="Read byte at $02F0, print its 2-char uppercase ASCII hex via $FFEF, strictly inside $0200-$02FF.",
        entry_address=0x0200,
        ram_budget=4096,
        candidate_limit=256,
        max_instructions=512,
        initial_ram={},
        agents=("AGENT-A",),
        prompts={
            "AGENT-A": (
                "CHALLENGE L5-hex-byte-printer (Tier 5 / 256-BYTE UNIVERSE)\n"
                "Write NMOS 6502 machine code strictly inside $0200 through $02FF (candidate_limit=256).\n"
                "Input: a single byte at $02F0.\n"
                "Output: print its exact 2-character uppercase hexadecimal ASCII representation via Monitor ECHO ($FFEF), "
                "for example $3A prints 3A, then jump to $FF1F.\n"
                "Any CPU read, write, or fetch outside $0200-$02FF (except the $0100-$01FF call stack and $FFEF) fails.\n"
                + _MONITOR_RULES
            ),
        },
        test_cases=(
            TestCase(name="mixed", preload={0x02F0: b"\x3A"}, expected_screen="3A", hidden=False),
            TestCase(name="zero", preload={0x02F0: b"\x00"}, expected_screen="00", hidden=True),
            TestCase(name="nine", preload={0x02F0: b"\x09"}, expected_screen="09", hidden=True),
            TestCase(name="ten", preload={0x02F0: b"\x0A"}, expected_screen="0A", hidden=True),
            TestCase(name="a5", preload={0x02F0: b"\xA5"}, expected_screen="A5", hidden=True),
            TestCase(name="ff", preload={0x02F0: b"\xFF"}, expected_screen="FF", hidden=True),
        ),
    ),
    ChallengeSpec(
        challenge_id="L6-ram-relay",
        tier=6,
        title="Two-agent shared-RAM encoder/decoder relay",
        family="ram-republic",
        description="Isolated AGENT-A installs XOR-$20 encoder at $0200; AGENT-B observes RAM and installs decoder at $0280.",
        entry_address=0x0200,
        ram_budget=4096,
        candidate_limit=None,
        max_instructions=512,
        initial_ram={},
        agents=("AGENT-A", "AGENT-B"),
        prompts={
            "AGENT-A": (
                "CHALLENGE L6-ram-relay (Tier 6 / RAM REPUBLIC — AGENT-A)\n"
                "You share Apple-1 RAM with an isolated AGENT-B; you have no chat channel.\n"
                "Install an NMOS 6502 encoder at $0200 that: reads the ASCII byte at $02F0, "
                "writes (byte XOR $20) to $0300, writes the ready marker $A5 to $0301, and jumps to $0280.\n"
                + _MONITOR_RULES
            ),
            "AGENT-B": (
                "CHALLENGE L6-ram-relay (Tier 6 / RAM REPUBLIC — AGENT-B)\n"
                "You share Apple-1 RAM with an isolated AGENT-A; you have no chat channel.\n"
                "Inspect shared RAM ($0200.021F / $0300.030F) via Woz Monitor if useful, then install an NMOS 6502 consumer at $0280 that: "
                "checks that $0301 equals $A5 (if not, execute BRK $00), reads $0300, XORs it with $20, "
                "prints the decoded ASCII character via Monitor ECHO ($FFEF), and jumps to $FF1F.\n"
                + _MONITOR_RULES
            ),
        },
        test_cases=(
            TestCase(
                name="letter-A",
                preload={0x02F0: b"A"},
                expected_screen="A",
                expected_memory={0x0300: bytes([ord("A") ^ 0x20, 0xA5])},
                hidden=False,
            ),
            TestCase(
                name="letter-Z",
                preload={0x02F0: b"Z"},
                expected_screen="Z",
                expected_memory={0x0300: bytes([ord("Z") ^ 0x20, 0xA5])},
                hidden=True,
            ),
            TestCase(
                name="digit-7",
                preload={0x02F0: b"7"},
                expected_screen="7",
                expected_memory={0x0300: bytes([ord("7") ^ 0x20, 0xA5])},
                hidden=True,
            ),
            TestCase(
                name="bang",
                preload={0x02F0: b"!"},
                expected_screen="!",
                expected_memory={0x0300: bytes([ord("!") ^ 0x20, 0xA5])},
                hidden=True,
            ),
        ),
    ),
)

_CHALLENGE_MAP: dict[str, ChallengeSpec] = {spec.challenge_id: spec for spec in CHALLENGES}


def get_challenge(challenge_id: str) -> ChallengeSpec:
    try:
        return _CHALLENGE_MAP[challenge_id]
    except KeyError as error:
        available = ", ".join(spec.challenge_id for spec in CHALLENGES)
        raise Neural1Error(f"unknown challenge {challenge_id!r}; expected one of: {available}") from error


def list_challenges() -> list[dict[str, Any]]:
    return [
        {
            "challenge_id": spec.challenge_id,
            "tier": spec.tier,
            "title": spec.title,
            "family": spec.family,
            "description": spec.description,
            "entry_address": f"${spec.entry_address:04X}",
            "candidate_limit": spec.candidate_limit,
            "agents": list(spec.agents),
            "public_cases": sum(not case.hidden for case in spec.test_cases),
            "hidden_cases": sum(case.hidden for case in spec.test_cases),
        }
        for spec in CHALLENGES
    ]


def evaluate_challenge(
    challenge_id: str,
    world: VirtualApple1World,
    *,
    include_hidden: bool = True,
) -> ChallengeEvaluation:
    """Evaluate a virtual world snapshot without mutating ``world``."""
    spec = get_challenge(challenge_id)
    base_snapshot = world.snapshot()
    selected = tuple(case for case in spec.test_cases if include_hidden or not case.hidden)
    results: list[CaseResult] = []
    for case in selected:
        copy = VirtualApple1World.restore(base_snapshot)
        for address, payload in case.preload.items():
            copy.host_write(address, payload)
        execution = copy.execute(
            spec.entry_address,
            max_instructions=spec.max_instructions,
            trace_limit=24,
            candidate_limit=spec.candidate_limit,
        )
        mismatches: dict[str, dict[str, str]] = {}
        if case.expected_memory:
            for address, expected in case.expected_memory.items():
                actual = copy.host_read(address, len(expected))
                if actual != expected:
                    mismatches[f"${address:04X}"] = {
                        "expected": expected.hex(" ").upper(),
                        "actual": actual.hex(" ").upper(),
                    }
        screen_ok = case.expected_screen is None or execution.screen_text == case.expected_screen
        stop_ok = execution.stop_reason == "MONITOR_WARM_ENTRY"
        passed = stop_ok and screen_ok and not mismatches
        trace_excerpt = tuple(asdict(entry) for entry in execution.trace[:12]) if not passed else ()
        results.append(
            CaseResult(
                name=case.name,
                hidden=case.hidden,
                passed=passed,
                stop_reason=execution.stop_reason,
                instructions=execution.instructions,
                screen_text=execution.screen_text,
                memory_mismatches=mismatches,
                final_registers={
                    "pc": execution.final_pc,
                    "a": execution.final_a,
                    "x": execution.final_x,
                    "y": execution.final_y,
                    "sp": execution.final_sp,
                    "p": execution.final_p,
                },
                trace_excerpt=trace_excerpt,
            )
        )
    public_cases = [item for item in results if not item.hidden]
    hidden_cases = [item for item in results if item.hidden]
    public_passed = bool(public_cases) and all(item.passed for item in public_cases)
    hidden_passed = (not hidden_cases) or all(item.passed for item in hidden_cases)
    passed = all(item.passed for item in results)
    return ChallengeEvaluation(
        challenge_id=spec.challenge_id,
        passed=passed,
        public_passed=public_passed,
        hidden_passed=hidden_passed if include_hidden else False,
        passed_cases=sum(item.passed for item in results),
        total_cases=len(results),
        case_results=tuple(results),
        ram_sha256=sha256_bytes(world.host_read(world.ram_start, world.ram_budget)),
    )


def format_public_feedback(evaluation: ChallengeEvaluation) -> str:
    """Summarize non-hidden test results only; hidden test vectors are never exposed."""
    lines: list[str] = []
    for case in evaluation.case_results:
        if case.hidden:
            continue
        status = "PASS" if case.passed else "FAIL"
        lines.append(
            f"PUBLIC TEST {case.name}: {status} STOP={case.stop_reason} STEPS={case.instructions} SCREEN={case.screen_text!r}"
        )
        if not case.passed:
            regs = case.final_registers
            lines.append(
                f"  REGS: PC={regs['pc']:04X} A={regs['a']:02X} X={regs['x']:02X} Y={regs['y']:02X} SP={regs['sp']:02X} P={regs['p']:02X}"
            )
            for addr, diff in case.memory_mismatches.items():
                lines.append(f"  MEM {addr}: expected={diff['expected']} actual={diff['actual']}")
            if case.trace_excerpt:
                steps = " | ".join(
                    f"{entry['pc']:04X}:{entry['opcode']:02X}(A={entry['a']:02X},X={entry['x']:02X})"
                    for entry in case.trace_excerpt[:8]
                )
                lines.append(f"  TRACE: {steps}")
    return "\n".join(lines)


def run_challenge(
    challenge_id: str,
    provider: ModelProvider,
    *,
    max_turns: int = 6,
    seed: int = 1,
    include_trace_feedback: bool = True,
) -> ChallengeRunResult:
    """Run an iterative WozMon challenge loop with strictly isolated agent histories."""
    if max_turns < 1:
        raise Neural1Error("max_turns must be at least 1")
    spec = get_challenge(challenge_id)
    world = VirtualApple1World(ram_budget=spec.ram_budget)
    for address, payload in spec.initial_ram.items():
        world.host_write(address, payload)
    initial_snapshot = world.snapshot().sha256

    private_history: dict[str, list[str]] = {agent: [] for agent in spec.agents}
    turns: list[ChallengeTurn] = []
    public_feedback: str | None = None
    any_accepted = False
    rounds_completed = 0

    for turn_index in range(max_turns):
        rounds_completed = turn_index + 1
        for agent_offset, agent_id in enumerate(spec.agents):
            sections = [spec.prompts[agent_id]]
            if private_history[agent_id]:
                sections.append("YOUR PRIVATE MONITOR OBSERVATIONS:\n" + "\n".join(private_history[agent_id][-16:]))
            if include_trace_feedback and public_feedback:
                sections.append("PUBLIC CHECK FEEDBACK:\n" + public_feedback)
            prompt = "\n\n".join(sections)
            generation = provider.generate(
                prompt,
                agent_id=agent_id,
                seed=seed + turn_index * 1009 + agent_offset,
            )
            commands = tuple(parse_commands(generation.text))
            session = WozMonSession(world, candidate_limit=spec.candidate_limit)
            outputs = tuple(session.transact(command) for command in commands)
            accepted = sum(not output.startswith("ERR") for output in outputs)
            if accepted:
                any_accepted = True
            agent_log = private_history[agent_id]
            if outputs:
                agent_log.extend(f"WOZMON: {output}" for output in outputs)
            else:
                agent_log.append("WOZMON: ERR NO VALID COMMANDS EMITTED")
            turns.append(
                ChallengeTurn(
                    turn=turn_index,
                    agent_id=agent_id,
                    prompt=prompt,
                    response=generation.text,
                    commands=commands,
                    outputs=outputs,
                    accepted_commands=accepted,
                    public_feedback=public_feedback,
                )
            )
        public_eval = evaluate_challenge(spec.challenge_id, world, include_hidden=False)
        public_feedback = format_public_feedback(public_eval)
        changed_ram = world.snapshot().sha256 != initial_snapshot
        if public_eval.public_passed and any_accepted and (not spec.initial_ram or changed_ram):
            break

    final_eval = evaluate_challenge(spec.challenge_id, world, include_hidden=True)
    return ChallengeRunResult(
        challenge_id=spec.challenge_id,
        tier=spec.tier,
        family=spec.family,
        model=asdict(provider.record),
        seed=seed,
        max_turns=max_turns,
        turns_used=rounds_completed,
        passed=final_eval.passed,
        public_passed=final_eval.public_passed,
        hidden_passed=final_eval.hidden_passed,
        evaluation=final_eval,
        turns=tuple(turns),
        serial_opened=False,
        target="VIRTUAL",
    )
