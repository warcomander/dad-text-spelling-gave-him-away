"""Spelling Gave Him Away — one text reply from a dad to his kid."""
import os
ENTRY = ("No. Tell your brother no too. He texted me from your phone "
         "and his spelling gave him away.")
def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.startswith("No. Tell your brother")
    assert ENTRY.endswith("gave him away.")
    assert len(ENTRY) == 90  # gate limit is 160; every word earns its place
    assert ENTRY.count(".") == 3  # three blunt beats: refusal, reveal, burn
    assert "brother" in ENTRY and "spelling" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
if __name__ == "__main__":
    main()
