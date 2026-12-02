# maxmatch algoritma -> memecah kalimat yang ditulis tanpa spasi mejadi kata kata
# 1. kalimat Bahasa Indonesia tanpa spasi sulit dipisah batas katanya
# 2. Use Maxmatch untuk choose kata terpanjang dari kamus yang cocok diawal kalimat, ulangi untuk sisahnya

VALID_WORDS = {
    "aku", "kamu", "dia", "kami", "kita", "mereka",
    "anak", "orang", "guru", "murid", "ibu", "ayah",
    "makan", "minum", "tidur", "belajar", "bermain", "bekerja",
    "membaca", "menulis", "sekolah", "rumah", "kantor", "pasar",
    "taman", "bola", "buku", "meja", "kursi", "mobil", "motor",
    "pagi", "siang", "sore", "malam", "pergi", "datang", "pulang",
}


def maxmatch(sentence: str, dictionary: set[str] = VALID_WORDS) -> list[str]:
    """Memecah kalimat tanpa spasi menjadi daftar kata menggunakan algoritma MaxMatch."""
    if not sentence:
        return []

    text = sentence.lower()
    words = []
    i = 0

    while i < len(text):
        matched = None
        for j in range(len(text), i, -1):
            candidate = text[i:j]
            if candidate in dictionary:
                matched = candidate
                break

        if matched:
            words.append(matched)
            i += len(matched)
        else:
            words.append(text[i])
            i += 1

    return words


if __name__ == "__main__":
    kalimat = "akubermainbola"
    hasil = maxmatch(kalimat)
    print("Input :", kalimat)
    print("Output:", hasil)
    print("Gabung:", " ".join(hasil))
