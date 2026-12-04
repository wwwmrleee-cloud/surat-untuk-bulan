#!/usr/bin/env python3
"""Surat untuk Bulan — cerita pendek terbaik untuk animasi AI.

Menulis satu cerita pendek berbahasa Indonesia (maksimal 1000 karakter)
ke /output/entry.txt. Cerita: Nara, 8 tahun, menulis surat untuk Bulan
karena ibunya "tinggal di bulan"; cahaya bulan mengeja balasan di genting,
dan ternyata Ayahlah yang setiap malam memanjat atap dengan senter dan
cermin kecil untuk menulis balasan itu.
"""

import hashlib
import os

STORY = (
    "Setiap malam, Nara, delapan tahun, menulis surat untuk Bulan. "
    "'Ibu, di bulan dingin tidak? Aku sudah bisa mengikat tali sepatu sendiri.'\n"
    "\n"
    "Ia melipat surat itu menjadi pesawat kertas dan melemparkannya dari atap. "
    "Pesawat itu melayang sebentar, lalu jatuh ke halaman\u2014setiap kali.\n"
    "\n"
    "Suatu malam, cahaya bulan jatuh ke atap dan membentuk kata-kata "
    "di atas genting: TERIMA KASIH, NARA.\n"
    "\n"
    "Nara menangis. Bulan menjawab!\n"
    "\n"
    "Esoknya ia menulis lebih panjang. Malam berikutnya, kata-kata itu "
    "muncul lagi: IBU BANGGA PADAMU.\n"
    "\n"
    "Tapi malam ketiga, Nara bersembunyi di balik cerobong asap dan menunggu. "
    "Pukul dua dini hari, sesosok bayangan memanjat atap: Ayah, dengan senter "
    "dan cermin kecil, memantulkan cahaya bulan ke genting, huruf demi huruf, "
    "tangan gemetar.\n"
    "\n"
    "Nara tidak bersuara. Ia turun, memeluk Ayah dari belakang, dan berbisik, "
    "'Ayah, besok giliran aku menulis balasan untuk Ibu.'\n"
    "\n"
    "Sejak malam itu, mereka menulis berdua\u2014satu surat untuk bulan, "
    "satu surat untuk Ayah."
)


def check_gate(text):
    """Gate yang sama dengan penilai: UTF-8, 1-1000 karakter, bukan spasi saja.
    Mengembalikan (lolos, alasan) supaya main() bisa memutuskan sendiri."""
    if not isinstance(text, str):
        return False, "entry harus berupa teks"
    if not (1 <= len(text) <= 1000):
        return False, "entry harus 1-1000 karakter, ini %d" % len(text)
    if not text.strip():
        return False, "entry tidak boleh hanya spasi"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry bukan UTF-8"
    return True, "ok"


def write_entry(text, path):
    """Tulis cerita ke path, buat direktorinya bila belum ada."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return path


def verify_entry(path, text):
    """Baca kembali file hasil tulis, pastikan byte-per-byte sama,
    kembalikan sha256-nya sebagai bukti deterministik."""
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != text:
        raise ValueError("output tidak sama dengan cerita")
    return hashlib.sha256(back.encode("utf-8")).hexdigest()


def main():
    ok, reason = check_gate(STORY)
    if not ok:
        raise ValueError(reason)
    path = write_entry(STORY, "/output/entry.txt")
    digest = verify_entry(path, STORY)
    print("wrote %s (%d chars, sha256 %s)" % (path, len(STORY), digest))


if __name__ == "__main__":
    main()
