"""Cerita Pendek Terbaik untuk Animasi AI — "Penambal Langit".

Writes one original Indonesian short story to /output/entry.txt
and prints it to stdout. Standard library only.
"""

STORY = (
    "Setiap sore, Darman menambal ban di bengkel kecilnya, tepat di bawah "
    "langit yang bocor. Hujan tidak turun di mana-mana — hanya di atas bangku "
    "kayu tempat istrinya dulu duduk menunggu, setetes demi setetes, seperti "
    "langit yang lupa menutup keran. Suatu malam Darman memanjat atap, "
    "mengoleskan lem, dan menempelkan tambalan ban ke langit. Paginya, "
    "seluruh kota basah kuyup — kecuali sepetak biru di atas bengkelnya, "
    "berbentuk persis payung merah istrinya. Orang-orang datang, berfoto, "
    "bertanya rahasianya. Darman hanya mengangkat bahu dan kembali menambal "
    "ban. Sekarang anak-anak tetangga berteduh di bawahnya setiap sore, "
    "sambil menunggu ban mereka ditambal. Di atas kepala mereka, langit biru "
    "itu diam-diam menahan hujan untuk satu orang yang sudah tak ada."
)


def main():
    out_dir = "/output"
    out_path = out_dir + "/entry.txt"
    import os

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(STORY)
    with open(out_path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != STORY or not (1 <= len(back) <= 1000) or not back.strip():
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("")
        raise SystemExit("entry.txt failed its own read-back check")
    print(STORY)


if __name__ == "__main__":
    main()
