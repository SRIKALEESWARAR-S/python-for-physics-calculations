from collections import Counter

PATTERN = "roygbv"
COMMAND = (
    "oroyoooyooroooryoyyrryryyoyoyovvrroooggogyygvooyyvgogoyvrogogooryvygyvoovogoygorogoggoovyyvgryryvovroooyvyoorvgyogryyyoyyvvogvgyoyyoogvgroyoyogyroogovyoogooyrvoggyrgyrgygyyrgogovggyovoooovrgvooogovoooyyvyovvyoroyygvrororrvoovovyryovoooyygoyvgggyyrvyoyvyoogovyyryrvgyyoovovoroooyovoyrovryyvoogooyggyvgryyvoyrgoyogvoovvgygryvyoyvoyoogygvryoogyoryyygoygvyvvoyyoyooryyovorvorooyoyoyooorvooogooryygygoooyvogovyovyooygrroyorvryvooyroyvgoyovyvygorrrvvgooygyyyyvvoogovyyyoyyrvvyyvyoyroorgyoyovyoovyvvogyyyyoyogvovrvgyryvooyvyyovgoroyvyooovoyvyyorvrroyryvyyoooovogyvvvoggyorovooyyovyrgyvyvyyvyyyoovoovrgooooovorvyyyooorroogggyyygoyoygyyvgyygyrovygyvorroovvooooooyyvyvoygryrogvoyvvoovgoyoyovvorooyovoyoyovyvyovrogogrooyvvgyvoyyyrgyrovrovgooyorygvoyooyoovygyroryvyovrooyvooyyrvrorvogyyoorgyvvyyyoryyrrygvrvovyvvroyoggvyrrovggggyyoogooggovyooyoroyyrvroyoovoyorogvyvyoryyroooogogyogyovogryygovroyvgoorryyvgygyoygoog"
)


def build_step_table(pattern: str) -> dict[tuple[str, str], int]:
    """Precompute strictly-forward distances (1..len(pattern)) between all color pairs."""
    n = len(pattern)
    index_of = {ch: i for i, ch in enumerate(pattern)}
    table: dict[tuple[str, str], int] = {}

    for src_ch, src_idx in index_of.items():
        for dst_ch, dst_idx in index_of.items():
            table[(src_ch, dst_ch)] = ((dst_idx - src_idx - 1) % n) + 1

    return table


def total_distance(command: str, pattern: str = PATTERN, start_char: str = "r") -> int:
    """Compute total distance traveled for a given instruction sequence."""
    step_table = build_step_table(pattern)
    current_char = start_char
    distance = 0

    for target_char in command:
        distance += step_table[(current_char, target_char)]
        current_char = target_char

    return distance


def rearrange_for_max_distance(
    command: str,
    pattern: str = PATTERN,
    start_char: str = "r",
) -> tuple[str, int]:
    """Greedily pick the remaining instruction that gives the largest forward step."""
    step_table = build_step_table(pattern)
    remaining = Counter(command)
    current_char = start_char
    rearranged: list[str] = []
    max_dist = 0

    for _ in range(len(command)):
        best_char = max(
            (ch for ch, cnt in remaining.items() if cnt > 0),
            key=lambda ch: step_table[(current_char, ch)],
        )
        step = step_table[(current_char, best_char)]
        rearranged.append(best_char)
        remaining[best_char] -= 1
        max_dist += step
        current_char = best_char

    return "".join(rearranged), max_dist


def main() -> None:
    # Verify Part 1 examples
    assert total_distance("obbvb") == 16
    assert total_distance("roygbv") == 11
    assert total_distance("vbgyor") == 30
    assert total_distance("vvvvvv") == 35

    # Verify Part 2 examples
    seq_1, dist_1 = rearrange_for_max_distance("rybryb")
    assert seq_1 == "rrbbyy" and dist_1 == 32

    seq_2, dist_2 = rearrange_for_max_distance("vrvbvg")
    assert seq_2 == "rvvvbg" and dist_2 == 33

    _, dist_3 = rearrange_for_max_distance("groovyyoyo")
    assert dist_3 == 55

    _, dist_4 = rearrange_for_max_distance("roygbvroygbvroygbv")
    assert dist_4 == 103

    # Part 1 and Part 2 for your program
    part1_dist = total_distance(COMMAND)
    rearranged_cmd, part2_dist = rearrange_for_max_distance(COMMAND)

    print(f"Original program distance (Part 1): {part1_dist}")
    print(f"Max distance after rearranging (Part 2): {part2_dist}")
    print(f"Rearranged program length: {len(rearranged_cmd)}")
    print(f"Rearranged program preview: {rearranged_cmd[:80]}...")


if __name__ == "__main__":
    main()