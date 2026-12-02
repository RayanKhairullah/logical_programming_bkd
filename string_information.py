# create string dan array -> implement operasi secera berurutan dan kembalikan hasil akhirnya
# 1. change string -> huruff besar (uppercase)
# 2. reverse string (mengambalikan string)
# 3. mengubah string-> huruf kecil (lowercase)
# 4. menduplikasi setiap karakter "abc" -> aabbcc (duplication)
# use def: stringTransformation(str, operasi[])


def stringTransformation(text: str, operasi: list[str]) -> str:
    """Menerapkan daftar operasi string secara berurutan."""
    ops = {
        "uppercase": lambda s: s.upper(),
        "reverse": lambda s: s[::-1],
        "lowercase": lambda s: s.lower(),
        "duplication": lambda s: "".join(c * 2 for c in s),
    }

    result = text
    for i, op in enumerate(operasi, start=1):
        if op not in ops:
            raise ValueError(f"Operasi tidak dikenal: {op}")
        result = ops[op](result)
        print(f"{i}. {op}: {result}")
    return result


if __name__ == "__main__":
    sample_text = "abc"
    sample_ops = ["uppercase", "reverse", "lowercase", "duplication"]
    print(stringTransformation(sample_text, sample_ops))