"""An urgent incident report, filed by the dog."""

CANINE_INCIDENT_REPORT = (
    "URGENT: The cat knocked your mug off the counter, looked me in the eye, "
    "and left me holding the evidence. I demand a lawyer and a walk."
)


def file_report(report: str = CANINE_INCIDENT_REPORT) -> int:
    length = len(report)
    if length > 160:
        raise RuntimeError(f"report runs {length} chars, over the 160 limit")
    if "cat" not in report.lower():
        raise RuntimeError("no cat, no crime to report")
    with open("/output/entry.txt", "w", encoding="utf-8") as evidence:
        evidence.write(report + "\n")
    print(report)
    return length


if __name__ == "__main__":
    file_report()
