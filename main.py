"""Christmas tree's complaint — entry for make.fun, rebuilt.

Rebuilt in this session after the previous build's session record
could not be bundled (discovery found zero sessions). Same line,
authored again here so the transcript reproduces the code.

The brief's example grievances (crooked star, tinsel, dry water
bowl, climbing cat) are the field's centre of mass, so the
complaint is one only this household could cause: the owner hung
the dogs' coats on the tree for a photo and gave its star to Mili,
the 4.5 kg Teddy. Object-voice accusation: a specific guilty act,
a lost star, and the last words flip tree into rack. One bank
detail, legible cold: exact weight and breed.
"""
import os


def get_line():
    opening = "Christmas morning: you hung the dogs' coats on me for a photo"
    loss = "and gave my star to Mili, 4.5 kg Teddy"
    # Cut check: dropping "Christmas morning" loses criterion one;
    # the coats plant the rack flip, so both stay.
    return f"{opening} {loss} — I'm not the tree anymore, I'm the rack."


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
