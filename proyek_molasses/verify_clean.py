import json

# Full reference script text
script_text = """
Bencana paling aneh dan mematikan dalam sejarah kota ini bukan disebabkan oleh api atau badai,
melainkan tsunami sirup gula setinggi dua lantai rumah.
Tahun 1919 di Boston, sebuah tangki baja raksasa menampung lebih dari delapan juta liter molase kental.
Warga sekitar sering mendengar tangki itu berderit dan bocor,
tapi pemiliknya hanya mengecat ulang tangki itu dengan warna cokelat agar kebocorannya tidak terlihat.
Lalu pada siang yang hangat, tangki itu meledak dengan suara menggelegar seperti bom.
Tunggu, bukankah sirup itu mengalir lambat?
Ternyata, saat jutaan liter cairan kental dilepaskan sekaligus,
gelombang setinggi tujuh meter tercipta dan melesat dengan kecepatan lima puluh enam kilometer per jam.
Molase yang hangat dan berat ini menghantam stasiun kereta, menyapu jembatan, dan menjebak orang-orang seperti lalat di atas lem perekat.
Saat terkena udara dingin luar, cairan ini langsung mengeras menjadi perangkap maut.
Ironisnya, selama puluhan tahun setelah tragedi itu,
warga Boston mengaku masih bisa mencium aroma manis gula terbakar setiap kali musim panas tiba.
Temukan lebih banyak kisah dan fakta menarik lainnya,
hanya di Enigmapedia.
"""

# Let's inspect the whisper words we have and verify their alignment with script
with open("d:/Video/proyek_molasses/input/words_clean.json", "r", encoding="utf-8") as f:
    words = json.load(f)

for i, w in enumerate(words):
    print(f"{i:03d}: '{w['w']}' [{w['s']} - {w['e']}]")
