"""
╔══════════════════════════════════════════╗
║        CONWAY'S GAME OF LIFE            ║
║         Dibuat dengan Python            ║
╚══════════════════════════════════════════╝
"""

import os
import time
import random
import sys

# ── Konfigurasi Tampilan ──────────────────────────────────────
LEBAR  = 40   # jumlah kolom
TINGGI = 20   # jumlah baris
HIDUP  = "█"  # karakter sel hidup
MATI   = "·"  # karakter sel mati
JEDA   = 0.12 # detik antar generasi

# ── Warna ANSI ────────────────────────────────────────────────
HIJAU   = "\033[92m"
KUNING  = "\033[93m"
CYAN    = "\033[96m"
MERAH   = "\033[91m"
PUTIH   = "\033[97m"
RESET   = "\033[0m"
TEBAL   = "\033[1m"
BIRU    = "\033[94m"

def bersihkan():
    os.system("cls" if os.name == "nt" else "clear")

# ══════════════════════════════════════════════════════════════
#  LOGIKA INTI GAME OF LIFE
# ══════════════════════════════════════════════════════════════

def buat_grid_kosong():
    return [[0] * LEBAR for _ in range(TINGGI)]

def hitung_tetangga(grid, r, c):
    """Hitung jumlah sel hidup di sekitar (r, c)."""
    total = 0
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr = (r + dr) % TINGGI   # grid melingkar (toroidal)
            nc = (c + dc) % LEBAR
            total += grid[nr][nc]
    return total

def langkah_berikutnya(grid):
    """Hasilkan generasi berikutnya."""
    baru = buat_grid_kosong()
    for r in range(TINGGI):
        for c in range(LEBAR):
            n = hitung_tetangga(grid, r, c)
            if grid[r][c] == 1:
                baru[r][c] = 1 if n in (2, 3) else 0
            else:
                baru[r][c] = 1 if n == 3 else 0
    return baru

def hitung_populasi(grid):
    return sum(sum(baris) for baris in grid)

# ══════════════════════════════════════════════════════════════
#  POLA / PRESET
# ══════════════════════════════════════════════════════════════

def grid_acak(kepadatan=0.3):
    grid = buat_grid_kosong()
    for r in range(TINGGI):
        for c in range(LEBAR):
            grid[r][c] = 1 if random.random() < kepadatan else 0
    return grid

def tempel_pola(grid, pola, baris_mulai, kolom_mulai):
    for r, baris in enumerate(pola):
        for c, val in enumerate(baris):
            nr = (baris_mulai + r) % TINGGI
            nc = (kolom_mulai + c) % LEBAR
            grid[nr][nc] = val
    return grid

# ── Definisi Pola Terkenal ────────────────────────────────────
POLA = {
    "glider": [
        [0, 1, 0],
        [0, 0, 1],
        [1, 1, 1],
    ],
    "blinker": [
        [1, 1, 1],
    ],
    "toad": [
        [0, 1, 1, 1],
        [1, 1, 1, 0],
    ],
    "beacon": [
        [1, 1, 0, 0],
        [1, 1, 0, 0],
        [0, 0, 1, 1],
        [0, 0, 1, 1],
    ],
    "pulsar": [
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
    ],
    "glider_gun": [
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
        [0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
        [1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [1,1,0,0,0,0,0,0,0,0,1,0,0,0,1,0,1,1,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    ],
}

def grid_glider():
    grid = buat_grid_kosong()
    tengah_r = TINGGI // 2 - 1
    tengah_c = LEBAR  // 2 - 1
    return tempel_pola(grid, POLA["glider"], tengah_r, tengah_c)

def grid_blinker():
    grid = buat_grid_kosong()
    return tempel_pola(grid, POLA["blinker"], TINGGI//2, LEBAR//2 - 1)

def grid_pulsar():
    grid = buat_grid_kosong()
    return tempel_pola(grid, POLA["pulsar"], TINGGI//2 - 6, LEBAR//2 - 6)

def grid_glider_gun():
    grid = buat_grid_kosong()
    return tempel_pola(grid, POLA["glider_gun"], 2, 2)

def grid_multi_glider():
    grid = buat_grid_kosong()
    posisi = [(1,1),(1,15),(10,5),(10,30),(5,20)]
    for r, c in posisi:
        tempel_pola(grid, POLA["glider"], r, c)
    return grid

def grid_simetri():
    """Pola simetri cermin acak."""
    grid = buat_grid_kosong()
    setengah = LEBAR // 2
    for r in range(TINGGI):
        for c in range(setengah):
            if random.random() < 0.35:
                grid[r][c] = 1
                grid[r][LEBAR - 1 - c] = 1
    return grid

# ══════════════════════════════════════════════════════════════
#  TAMPILAN
# ══════════════════════════════════════════════════════════════

def tampilkan_grid(grid, generasi, nama_pola, jeda):
    bersihkan()
    # Header
    print(f"{CYAN}{TEBAL}╔{'═'*42}╗{RESET}")
    print(f"{CYAN}{TEBAL}║{'CONWAY\'S GAME OF LIFE':^42}║{RESET}")
    print(f"{CYAN}{TEBAL}╠{'═'*42}╣{RESET}")
    print(f"{CYAN}{TEBAL}║{RESET} Pola   : {KUNING}{nama_pola:<31}{CYAN}{TEBAL}║{RESET}")
    pop = hitung_populasi(grid)
    print(f"{CYAN}{TEBAL}║{RESET} Generasi: {HIJAU}{generasi:<10}{RESET}  Populasi: {HIJAU}{pop:<10}{CYAN}{TEBAL}║{RESET}")
    print(f"{CYAN}{TEBAL}╠{'═'*42}╣{RESET}")

    # Grid
    batas = f"{CYAN}│{RESET}"
    print(f"{CYAN}{'┌' + '─'*LEBAR + '┐'}{RESET}")
    for baris in grid:
        baris_str = "".join(
            f"{HIJAU}{HIDUP}{RESET}" if sel else f"\033[90m{MATI}{RESET}"
            for sel in baris
        )
        print(f"{CYAN}│{RESET}{baris_str}{CYAN}│{RESET}")
    print(f"{CYAN}{'└' + '─'*LEBAR + '┘'}{RESET}")

    # Footer
    print(f"\n{KUNING}  [ENTER]{RESET} Jeda/Lanjut  "
          f"{KUNING}[Q]{RESET} Keluar  "
          f"{KUNING}[+/-]{RESET} Kecepatan")
    print(f"  Kecepatan saat ini: {HIJAU}{jeda:.2f}s{RESET}/generasi")

# ══════════════════════════════════════════════════════════════
#  LOOP SIMULASI
# ══════════════════════════════════════════════════════════════

def jalankan_simulasi(grid, nama_pola="Custom", max_gen=500):
    """Jalankan simulasi dengan kontrol keyboard (non-blocking di Unix)."""
    generasi = 0
    jeda     = JEDA
    paused   = False

    # Coba aktifkan input non-blocking (Unix)
    try:
        import tty, termios, select
        unix_mode = True
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        tty.setcbreak(fd)
    except Exception:
        unix_mode = False

    def cek_input():
        """Baca 1 karakter tanpa menunggu (Unix) atau lewati (Windows)."""
        if unix_mode:
            if select.select([sys.stdin], [], [], 0)[0]:
                return sys.stdin.read(1).lower()
        return None

    try:
        while generasi < max_gen:
            tampilkan_grid(grid, generasi, nama_pola, jeda)

            if not paused:
                grid = langkah_berikutnya(grid)
                generasi += 1

            # Tunggu dengan cek input tiap ~30ms
            iterasi = max(1, int(jeda / 0.03))
            for _ in range(iterasi):
                ch = cek_input()
                if ch == 'q':
                    return
                elif ch == '\r' or ch == '\n' or ch == ' ':
                    paused = not paused
                elif ch == '+':
                    jeda = max(0.03, jeda - 0.05)
                elif ch == '-':
                    jeda = min(1.0, jeda + 0.05)
                time.sleep(0.03)

            if paused:
                time.sleep(0.05)

    finally:
        if unix_mode:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)

    # Jika tidak ada kontrol non-blocking (Windows), pakai cara sederhana
    if not unix_mode:
        _simulasi_sederhana(grid, nama_pola, max_gen)


def _simulasi_sederhana(grid, nama_pola, max_gen):
    """Fallback simulasi sederhana tanpa kontrol keyboard."""
    generasi = 0
    jeda = JEDA
    print(f"\n{KUNING}[Tekan Ctrl+C untuk berhenti]{RESET}\n")
    try:
        while generasi < max_gen:
            tampilkan_grid(grid, generasi, nama_pola, jeda)
            grid = langkah_berikutnya(grid)
            generasi += 1
            time.sleep(jeda)
    except KeyboardInterrupt:
        pass

# ══════════════════════════════════════════════════════════════
#  EDITOR GRID MANUAL
# ══════════════════════════════════════════════════════════════

def editor_manual():
    """Pengguna memasukkan koordinat sel hidup secara manual."""
    bersihkan()
    print(f"{CYAN}{TEBAL}╔══════════════════════════════╗")
    print(f"║     EDITOR GRID MANUAL      ║")
    print(f"╚══════════════════════════════╝{RESET}")
    print(f"\nGrid ukuran {LEBAR}×{TINGGI}")
    print(f"Masukkan koordinat {KUNING}baris,kolom{RESET} (0-indeks)")
    print(f"Ketik {KUNING}'selesai'{RESET} jika sudah.\n")

    grid = buat_grid_kosong()
    while True:
        try:
            masukan = input(f"  {HIJAU}Koordinat (baris,kolom){RESET}: ").strip().lower()
            if masukan in ("selesai", "done", "q", ""):
                break
            b, k = map(int, masukan.split(","))
            if 0 <= b < TINGGI and 0 <= k < LEBAR:
                grid[b][k] = 1
                print(f"  {HIJAU}✓ Sel ({b},{k}) dihidupkan{RESET}")
            else:
                print(f"  {MERAH}✗ Di luar batas! Baris 0-{TINGGI-1}, Kolom 0-{LEBAR-1}{RESET}")
        except ValueError:
            print(f"  {MERAH}✗ Format salah, gunakan: baris,kolom{RESET}")
        except (EOFError, KeyboardInterrupt):
            break

    if hitung_populasi(grid) == 0:
        print(f"\n  {KUNING}Tidak ada sel yang dipilih. Kembali ke menu.{RESET}")
        time.sleep(1.5)
        return

    jalankan_simulasi(grid, "Manual/Custom")

# ══════════════════════════════════════════════════════════════
#  MENU UTAMA
# ══════════════════════════════════════════════════════════════

MENU_ITEMS = [
    ("1", "Pola Acak",            lambda: (grid_acak(),         "Acak")),
    ("2", "Glider",               lambda: (grid_glider(),       "Glider")),
    ("3", "Blinker (Osilator)",   lambda: (grid_blinker(),      "Blinker")),
    ("4", "Pulsar",               lambda: (grid_pulsar(),       "Pulsar")),
    ("5", "Glider Gun (Gosper)",  lambda: (grid_glider_gun(),   "Glider Gun")),
    ("6", "Multi Glider",         lambda: (grid_multi_glider(), "Multi Glider")),
    ("7", "Simetri Cermin Acak",  lambda: (grid_simetri(),      "Simetri Cermin")),
]

def tampilkan_menu():
    bersihkan()
    print(f"""
{CYAN}{TEBAL}╔══════════════════════════════════════════╗
║        CONWAY'S GAME OF LIFE            ║
║      Simulasi Kehidupan Sel             ║
╠══════════════════════════════════════════╣{RESET}
""")
    for nomor, nama, _ in MENU_ITEMS:
        print(f"  {KUNING}[{nomor}]{RESET} {nama}")
    print(f"  {KUNING}[8]{RESET} Edit Grid Manual")
    print(f"  {KUNING}[9]{RESET} Tentang Game of Life")
    print(f"  {KUNING}[0]{RESET} Keluar")
    print(f"\n{CYAN}{'─'*44}{RESET}")

def halaman_tentang():
    bersihkan()
    print(f"""
{CYAN}{TEBAL}╔══════════════════════════════════════════╗
║         TENTANG GAME OF LIFE            ║
╚══════════════════════════════════════════╝{RESET}

{TEBAL}Apa itu Conway's Game of Life?{RESET}
  Diciptakan oleh matematikawan {HIJAU}John Horton Conway{RESET}
  pada tahun {HIJAU}1970{RESET}. Ini adalah simulasi otomaton
  seluler (cellular automaton), bukan game biasa.

{TEBAL}Aturan Sederhana:{RESET}
  {KUNING}1.{RESET} Sel hidup dengan 2-3 tetangga → tetap hidup
  {KUNING}2.{RESET} Sel hidup dengan <2 tetangga  → mati (sepi)
  {KUNING}3.{RESET} Sel hidup dengan >3 tetangga  → mati (padat)
  {KUNING}4.{RESET} Sel mati dengan tepat 3 tetangga → hidup

{TEBAL}Kontrol Simulasi:{RESET}
  {KUNING}[ENTER/Spasi]{RESET} Jeda / Lanjutkan
  {KUNING}[+]{RESET}          Percepat simulasi
  {KUNING}[-]{RESET}          Perlambat simulasi
  {KUNING}[Q]{RESET}          Kembali ke menu

{TEBAL}Pola Terkenal:{RESET}
  {HIJAU}Glider{RESET}     → bergerak diagonal
  {HIJAU}Blinker{RESET}    → berosilasi (hidup-mati-hidup)
  {HIJAU}Pulsar{RESET}     → osilator periode-3
  {HIJAU}Glider Gun{RESET} → menghasilkan glider terus-menerus

{KUNING}Catatan:{RESET} Grid bersifat toroidal (melingkar),
sisi kanan terhubung ke kiri, atas ke bawah.
""")
    input(f"  {KUNING}[Tekan ENTER untuk kembali]{RESET} ")

def main():
    print(f"\n{HIJAU}{TEBAL}Memuat Conway's Game of Life...{RESET}")
    time.sleep(0.8)

    while True:
        tampilkan_menu()
        try:
            pilihan = input(f"\n  {TEBAL}Pilih menu{RESET} [{KUNING}0-9{RESET}]: ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if pilihan == "0":
            bersihkan()
            print(f"\n{HIJAU}{TEBAL}Terima kasih telah bermain! Sampai jumpa!{RESET}\n")
            break
        elif pilihan == "8":
            editor_manual()
        elif pilihan == "9":
            halaman_tentang()
        else:
            # Cari di tabel menu
            aksi = None
            for nomor, nama, fn in MENU_ITEMS:
                if pilihan == nomor:
                    aksi = fn
                    break
            if aksi:
                grid, nama_pola = aksi()
                jalankan_simulasi(grid, nama_pola)
            else:
                print(f"\n  {MERAH}Pilihan tidak valid. Coba lagi.{RESET}")
                time.sleep(1)


if __name__ == "__main__":
    main()