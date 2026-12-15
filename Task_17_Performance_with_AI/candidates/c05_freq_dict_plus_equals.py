"""Candidate 5: word_frequency using manual dict + += concatenation instead of Counter + join."""


def word_frequency(text: str) -> str:
    words = [w.lower() for w in text.split() if w]
    if not words:
        return ""
    counts: dict[str, int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    sorted_items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    report = ""
    for word, count in sorted_items:
        if report:
            report += "\n"
        report += f"{word}: {count}"
    return report
