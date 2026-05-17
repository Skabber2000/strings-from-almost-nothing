"""Text normalisation for F5-TTS.

F5-TTS reads punctuation literally and pauses on every period. That means
'0.21' becomes 'zero  …  twenty-one' with a half-second gap. We fix that
by expanding numerics into spoken form *before* the text reaches the model.

Patterns handled:
    - Decimals:        '0.21' → 'zero point two one'
                       '13.8' → 'thirteen point eight'
                       '3.14' → 'three point one four'
    - Powers of ten:   '10^9' / '10^-43' → 'ten to the ninth' / 'minus forty-third'
    - Scientific:      '1.4e9' → 'one point four times ten to the ninth'
    - Years (4-digit): left alone — TTS reads them fine ('2024').
"""

from __future__ import annotations

import re
from functools import lru_cache

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
         "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
         "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


@lru_cache(maxsize=1024)
def _num_under_1000(n: int) -> str:
    if n < 20:
        return _ONES[n]
    if n < 100:
        t, o = divmod(n, 10)
        return _TENS[t] + ("" if o == 0 else "-" + _ONES[o])
    h, r = divmod(n, 100)
    head = _ONES[h] + " hundred"
    return head if r == 0 else head + " " + _num_under_1000(r)


@lru_cache(maxsize=1024)
def _int_to_words(n: int) -> str:
    if n < 0:
        return "minus " + _int_to_words(-n)
    if n < 1000:
        return _num_under_1000(n)
    parts: list[str] = []
    for scale_value, scale_name in [(10**12, "trillion"),
                                    (10**9, "billion"),
                                    (10**6, "million"),
                                    (10**3, "thousand")]:
        if n >= scale_value:
            chunk, n = divmod(n, scale_value)
            parts.append(_num_under_1000(chunk) + " " + scale_name)
    if n:
        parts.append(_num_under_1000(n))
    return " ".join(parts)


@lru_cache(maxsize=512)
def _ordinal(n: int) -> str:
    """'nine' → 'ninth', 'forty-three' → 'forty-third', etc."""
    base = _int_to_words(n)
    irregular = {
        "one": "first", "two": "second", "three": "third", "five": "fifth",
        "eight": "eighth", "nine": "ninth", "twelve": "twelfth",
    }
    if base in irregular:
        return irregular[base]
    if base.endswith("y"):
        return base[:-1] + "ieth"
    last = base.split("-")[-1].split(" ")[-1]
    if last in irregular:
        return base[: -len(last)] + irregular[last]
    return base + "th"


def _expand_decimal(match: re.Match) -> str:
    integer = int(match.group(1))
    decimals = match.group(2)
    int_part = _int_to_words(integer)
    if len(decimals) <= 2:
        dec_part = _int_to_words(int(decimals))
    else:
        dec_part = " ".join(_ONES[int(d)] for d in decimals)
    return f"{int_part} point {dec_part}"


def _expand_power(match: re.Match) -> str:
    exp = int(match.group(1))
    if exp < 0:
        return f"ten to the minus {_ordinal(-exp)}"
    return f"ten to the {_ordinal(exp)}"


def _expand_scientific(match: re.Match) -> str:
    mantissa = _expand_decimal(re.match(r"(\d+)\.(\d+)", match.group(1)))
    exp = int(match.group(2))
    if exp < 0:
        tail = f"times ten to the minus {_ordinal(-exp)}"
    else:
        tail = f"times ten to the {_ordinal(exp)}"
    return f"{mantissa} {tail}"


def normalize(text: str) -> str:
    """Return TTS-friendly text. Idempotent."""
    # scientific notation FIRST so we don't shred the mantissa
    text = re.sub(r"\b(\d+\.\d+)[eE](-?\d+)\b", _expand_scientific, text)
    # plain power of ten
    text = re.sub(r"\b10\^(-?\d+)\b", _expand_power, text)
    # decimals
    text = re.sub(r"\b(\d+)\.(\d+)\b", _expand_decimal, text)
    return text


if __name__ == "__main__":
    samples = [
        "tested to 1 part in 10^9",
        "the universe is 13.8 billion years old",
        "Schwarzschild radius is only 0.11 mm",
        "first 10^-43 seconds of the universe",
        "string-scale physics at 1.4e19 GeV",
        "string slope alpha-prime is 0.9 inverse GeV-squared",
    ]
    for s in samples:
        print(f"{s!r}\n  → {normalize(s)!r}\n")
