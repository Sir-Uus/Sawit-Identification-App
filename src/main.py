import flet as ft
import asyncio
import sqlite3
import hashlib

BG_DARK = "#1a1a1a"
BG_CARD = "#242424"
ORANYE = "#E85D04"
HIJAU_MATANG = "#2D6A4F"
MERAH_MENTAH = "#7B2D2D"
PUTIH = "#FFFFFF"
ABU = "#888888"
ABU_TERANG = "#CCCCCC"
BG_INPUT = "#2a2a2a"
BORDER_INPUT = "#3a3a3a"

WARNA_OPTIONS = [
    {"label": "COKLAT", "hex": "#6B3A2A", "value": "coklat"},
    {"label": "ORANYE", "hex": "#E85D04", "value": "oranye"},
    {"label": "HITAM", "hex": "#2A2A2A", "value": "hitam"},
]

DB_PATH = "sawit_users.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def hash_pw(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


def db_register(username: str, password: str) -> tuple:
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username.strip(), hash_pw(password)),
        )
        conn.commit()
        conn.close()
        return True, "Akun berhasil dibuat!"
    except sqlite3.IntegrityError:
        return False, "Username sudah digunakan."
    except Exception as e:
        return False, str(e)


def db_login(username: str, password: str) -> tuple:
    try:
        conn = sqlite3.connect(DB_PATH)
        row = conn.execute(
            "SELECT username FROM users WHERE username=? AND password=?",
            (username.strip(), hash_pw(password)),
        ).fetchone()
        conn.close()
        if row:
            return True, row[0]
        return False, "Username atau password salah."
    except Exception as e:
        return False, str(e)


init_db()


def logo_badge():
    return ft.Container(
        width=40,
        height=40,
        border_radius=20,
        bgcolor=ORANYE,
        alignment=ft.Alignment(0, 0),
        content=ft.Icon(ft.Icons.LOCAL_FIRE_DEPARTMENT, color=PUTIH, size=22),
    )


def tombol_solid(label, on_tap, color=ORANYE, lebar=320):
    return ft.GestureDetector(
        on_tap=on_tap,
        content=ft.Container(
            width=lebar,
            height=52,
            border_radius=26,
            bgcolor=color,
            alignment=ft.Alignment(0, 0),
            content=ft.Text(
                label,
                size=14,
                weight=ft.FontWeight.W_700,
                color=PUTIH,
                style=ft.TextStyle(letter_spacing=1.5),
            ),
        ),
    )


def tombol_outline(label, on_tap, lebar=320):
    return ft.GestureDetector(
        on_tap=on_tap,
        content=ft.Container(
            width=lebar,
            height=52,
            border_radius=26,
            border=ft.Border(
                left=ft.BorderSide(1.5, ABU),
                right=ft.BorderSide(1.5, ABU),
                top=ft.BorderSide(1.5, ABU),
                bottom=ft.BorderSide(1.5, ABU),
            ),
            alignment=ft.Alignment(0, 0),
            content=ft.Text(
                label,
                size=14,
                weight=ft.FontWeight.W_700,
                color=ABU_TERANG,
                style=ft.TextStyle(letter_spacing=1.5),
            ),
        ),
    )


def input_field(label, password=False, can_reveal=False):
    return ft.TextField(
        label=label,
        password=password,
        can_reveal_password=can_reveal,
        width=320,
        border_radius=12,
        bgcolor=BG_INPUT,
        border_color=BORDER_INPUT,
        focused_border_color=ORANYE,
        label_style=ft.TextStyle(color=ABU),
        text_style=ft.TextStyle(color=PUTIH),
        cursor_color=ORANYE,
        color=PUTIH,
    )


def main(page: ft.Page):
    page.title = "MaturityCheck – Deteksi Kematangan Sawit"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = BG_DARK
    page.padding = 0

    state = {"warna": None, "brondolan": 0}

    def build_splash_view():
        return ft.View(
            route="/",
            padding=0,
            bgcolor=BG_DARK,
            controls=[
                ft.Stack(
                    expand=True,
                    controls=[
                        ft.Row(
                            expand=True,
                            spacing=0,
                            controls=[
                                ft.Container(
                                    expand=1,
                                    bgcolor="#111111",
                                    image=ft.DecorationImage(
                                        fit=ft.BoxFit.COVER, opacity=0.7
                                    ),
                                ),
                                ft.Container(
                                    expand=1,
                                    bgcolor="#111111",
                                    image=ft.DecorationImage(
                                        src="splash_sawit.jpg",
                                        fit=ft.BoxFit.COVER,
                                        opacity=0.3,
                                    ),
                                ),
                            ],
                        ),
                        ft.Container(
                            expand=True,
                            gradient=ft.LinearGradient(
                                begin=ft.Alignment(0, -1),
                                end=ft.Alignment(0, 1),
                                colors=[
                                    ft.Colors.with_opacity(0.0, "#000000"),
                                    ft.Colors.with_opacity(0.9, "#000000"),
                                ],
                            ),
                        ),
                        ft.Container(
                            expand=True,
                            padding=ft.Padding(32, 60, 32, 60),
                            content=ft.Column(
                                expand=True,
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "MATURITYCHECK",
                                        size=11,
                                        color=ABU,
                                        weight=ft.FontWeight.W_600,
                                        style=ft.TextStyle(letter_spacing=2),
                                    ),
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text(
                                                "DETEKSI\nKEMATA\nNGAN\nBUAH\nSAWIT",
                                                size=52,
                                                weight=ft.FontWeight.W_900,
                                                color=PUTIH,
                                                height=1.05,
                                            ),
                                            ft.Container(height=16),
                                            ft.Text(
                                                "Aplikasi untuk mendeteksi kematangan\nbuah dan menentukan jumlah brondolan.",
                                                size=13,
                                                color=ABU_TERANG,
                                                height=1.6,
                                            ),
                                            ft.Container(height=36),
                                            ft.GestureDetector(
                                                on_tap=lambda _: navigate_to("login"),
                                                content=ft.Container(
                                                    width=180,
                                                    height=48,
                                                    border_radius=24,
                                                    border=ft.Border(
                                                        left=ft.BorderSide(1.5, PUTIH),
                                                        right=ft.BorderSide(1.5, PUTIH),
                                                        top=ft.BorderSide(1.5, PUTIH),
                                                        bottom=ft.BorderSide(
                                                            1.5, PUTIH
                                                        ),
                                                    ),
                                                    alignment=ft.Alignment(0, 0),
                                                    content=ft.Text(
                                                        "MARI MULAI",
                                                        size=13,
                                                        weight=ft.FontWeight.W_700,
                                                        color=PUTIH,
                                                        style=ft.TextStyle(
                                                            letter_spacing=2
                                                        ),
                                                    ),
                                                ),
                                            ),
                                        ],
                                    ),
                                ],
                            ),
                        ),
                    ],
                )
            ],
        )

    def build_login_view():
        txt_user = input_field("Username")
        txt_pass = input_field("Password", password=True, can_reveal=True)
        lbl_err = ft.Text("", color="#FF6B6B", size=13)

        def do_login(e):
            if not txt_user.value or not txt_pass.value:
                lbl_err.value = "Isi username dan password terlebih dahulu."
                page.update()
                return

            ok, msg = db_login(txt_user.value, txt_pass.value)
            if ok:
                # Navigasi langsung tanpa mencoba mereset variabel kontrol yang akan dihancurkan
                navigate_to("pilih_warna")
            else:
                lbl_err.value = msg
                page.update()

        return ft.View(
            route="/login",
            padding=0,
            bgcolor=BG_DARK,
            controls=[
                ft.Container(
                    expand=True,
                    padding=ft.Padding(32, 60, 32, 40),
                    content=ft.Column(
                        expand=True,
                        scroll=ft.ScrollMode.AUTO,  # Mencegah error layar hitam karena overflow
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Row(
                                spacing=12,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    logo_badge(),
                                    ft.Text(
                                        "MATURITYCHECK",
                                        size=13,
                                        color=ABU,
                                        weight=ft.FontWeight.W_700,
                                        style=ft.TextStyle(letter_spacing=2),
                                    ),
                                ],
                            ),
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(
                                        "MASUK",
                                        size=48,
                                        weight=ft.FontWeight.W_900,
                                        color=PUTIH,
                                        height=1.0,
                                    ),
                                    ft.Text(
                                        "KE AKUN",
                                        size=48,
                                        weight=ft.FontWeight.W_900,
                                        color=PUTIH,
                                        height=1.0,
                                    ),
                                    ft.Text(
                                        "ANDA",
                                        size=48,
                                        weight=ft.FontWeight.W_900,
                                        color=ORANYE,
                                        height=1.0,
                                    ),
                                ],
                            ),
                            ft.Column(
                                spacing=14,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[txt_user, txt_pass, lbl_err],
                            ),
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=12,
                                controls=[
                                    tombol_solid("MASUK", do_login),
                                    ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=6,
                                        controls=[
                                            ft.Text(
                                                "Belum punya akun?", size=13, color=ABU
                                            ),
                                            ft.GestureDetector(
                                                on_tap=lambda _: navigate_to(
                                                    "register"
                                                ),
                                                content=ft.Text(
                                                    "Daftar sekarang",
                                                    size=13,
                                                    color=ORANYE,
                                                    weight=ft.FontWeight.W_700,
                                                ),
                                            ),
                                        ],
                                    ),
                                    tombol_outline(
                                        "KEMBALI", lambda _: navigate_back()
                                    ),  # Diubah ke navigate_back
                                ],
                            ),
                        ],
                    ),
                )
            ],
        )

    def build_register_view():
        txt_user = input_field("Username")
        txt_pass = input_field("Password", password=True, can_reveal=True)
        txt_pass2 = input_field("Konfirmasi Password", password=True, can_reveal=True)
        lbl_status = ft.Text("", size=13)

        async def do_register(e):
            if not txt_user.value or not txt_pass.value or not txt_pass2.value:
                lbl_status.value, lbl_status.color = (
                    "Semua kolom wajib diisi.",
                    "#FF6B6B",
                )
                page.update()
                return
            if txt_pass.value != txt_pass2.value:
                lbl_status.value, lbl_status.color = "Password tidak cocok.", "#FF6B6B"
                page.update()
                return
            if len(txt_pass.value) < 6:
                lbl_status.value, lbl_status.color = (
                    "Password minimal 6 karakter.",
                    "#FF6B6B",
                )
                page.update()
                return

            ok, msg = db_register(txt_user.value, txt_pass.value)
            if ok:
                lbl_status.value, lbl_status.color = (
                    "✓  Akun berhasil dibuat! Menuju login...",
                    "#4CAF50",
                )
                page.update()
                await asyncio.sleep(1.2)
                navigate_back()  # Cukup kembali (pop view) tanpa merender ulang login
            else:
                lbl_status.value, lbl_status.color = msg, "#FF6B6B"
                page.update()

        return ft.View(
            route="/register",
            padding=0,
            bgcolor=BG_DARK,
            controls=[
                ft.Container(
                    expand=True,
                    padding=ft.Padding(32, 60, 32, 40),
                    content=ft.Column(
                        expand=True,
                        scroll=ft.ScrollMode.AUTO,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Row(
                                spacing=12,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    logo_badge(),
                                    ft.Text(
                                        "MATURITYCHECK",
                                        size=13,
                                        color=ABU,
                                        weight=ft.FontWeight.W_700,
                                        style=ft.TextStyle(letter_spacing=2),
                                    ),
                                ],
                            ),
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(
                                        "BUAT",
                                        size=48,
                                        weight=ft.FontWeight.W_900,
                                        color=PUTIH,
                                        height=1.0,
                                    ),
                                    ft.Text(
                                        "AKUN",
                                        size=48,
                                        weight=ft.FontWeight.W_900,
                                        color=PUTIH,
                                        height=1.0,
                                    ),
                                    ft.Text(
                                        "BARU",
                                        size=48,
                                        weight=ft.FontWeight.W_900,
                                        color=ORANYE,
                                        height=1.0,
                                    ),
                                ],
                            ),
                            ft.Column(
                                spacing=14,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[txt_user, txt_pass, txt_pass2, lbl_status],
                            ),
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=12,
                                controls=[
                                    tombol_solid("DAFTAR SEKARANG", do_register),
                                    ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=6,
                                        controls=[
                                            ft.Text(
                                                "Sudah punya akun?", size=13, color=ABU
                                            ),
                                            ft.GestureDetector(
                                                on_tap=lambda _: navigate_back(),
                                                content=ft.Text(
                                                    "Masuk",
                                                    size=13,
                                                    color=ORANYE,
                                                    weight=ft.FontWeight.W_700,
                                                ),
                                            ),
                                        ],
                                    ),
                                    tombol_outline(
                                        "KEMBALI", lambda _: navigate_back()
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            ],
        )

    def build_pilih_warna_view():
        slider_text = ft.Text(
            "0",
            size=28,
            weight=ft.FontWeight.BOLD,
            color=ORANYE,
        )

        txt_status = ft.Text(
            "MASUKKAN JUMLAH BRONDOLAN",
            size=10,
            color=ABU,
            weight=ft.FontWeight.W_600,
            style=ft.TextStyle(letter_spacing=1.5),
        )

        selected_color = {"value": "oranye"}  # default terpilih = oranye (sesuai foto)

        def refresh_cards():
            for key, card in cards.items():
                card.scale = 1.18 if selected_color["value"] == key else 1.0
                card.border = (
                    ft.Border(
                        left=ft.BorderSide(2, ORANYE),
                        right=ft.BorderSide(2, ORANYE),
                        top=ft.BorderSide(2, ORANYE),
                        bottom=ft.BorderSide(2, ORANYE),
                    )
                    if selected_color["value"] == key
                    else None
                )
            page.update()

        def pilih_warna(warna):
            selected_color["value"] = warna
            state["warna"] = warna
            refresh_cards()

        def slider_changed(e):
            state["brondolan"] = int(e.control.value)
            slider_text.value = str(int(e.control.value))
            page.update()

        def make_card(warna_value, hex_color, label):
            is_selected = selected_color["value"] == warna_value
            return ft.Container(
                width=80,
                height=110,
                bgcolor=hex_color,
                border_radius=14,
                scale=1.18 if is_selected else 1.0,
                animate_scale=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                border=(
                    ft.Border(
                        left=ft.BorderSide(2, ORANYE),
                        right=ft.BorderSide(2, ORANYE),
                        top=ft.BorderSide(2, ORANYE),
                        bottom=ft.BorderSide(2, ORANYE),
                    )
                    if is_selected
                    else None
                ),
                alignment=ft.Alignment(0, 1),
                padding=ft.Padding(0, 0, 0, 10),
                content=ft.Text(
                    label,
                    size=10,
                    color=PUTIH,
                    weight=ft.FontWeight.W_700,
                    style=ft.TextStyle(letter_spacing=1),
                    text_align=ft.TextAlign.CENTER,
                ),
            )

        card_coklat = make_card("coklat", "#6B3A2A", "COKLAT")
        card_oranye = make_card("oranye", "#C2410C", "ORANYE")
        card_hitam = make_card("hitam", "#2A2A2A", "HITAM")

        cards = {
            "coklat": card_coklat,
            "oranye": card_oranye,
            "hitam": card_hitam,
        }

        def do_lanjut(e):
            if selected_color["value"] is None:
                page.snack_bar = ft.SnackBar(
                    ft.Text("Pilih warna terlebih dahulu!"), open=True
                )
                page.update()
                return
            state["warna"] = selected_color["value"]
            navigate_to("hasil")

        return ft.View(
            route="/pilih_warna",
            bgcolor=BG_DARK,
            padding=0,
            controls=[
                ft.Container(
                    expand=True,
                    padding=ft.Padding(24, 50, 24, 40),
                    content=ft.Column(
                        expand=True,
                        spacing=0,
                        controls=[
                            logo_badge(),
                            ft.Container(height=24),
                            ft.Container(
                                expand=True,
                                bgcolor="#22222E",
                                border_radius=24,
                                padding=ft.Padding(24, 28, 24, 28),
                                content=ft.Column(
                                    expand=True,
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Column(
                                            spacing=0,
                                            controls=[
                                                ft.Text(
                                                    "SESUAI",
                                                    size=34,
                                                    weight=ft.FontWeight.W_900,
                                                    color=PUTIH,
                                                    height=1.05,
                                                ),
                                                ft.Text(
                                                    "KAN",
                                                    size=34,
                                                    weight=ft.FontWeight.W_900,
                                                    color=PUTIH,
                                                    height=1.05,
                                                ),
                                                ft.Text(
                                                    "WARNA",
                                                    size=34,
                                                    weight=ft.FontWeight.W_900,
                                                    color=PUTIH,
                                                    height=1.05,
                                                ),
                                                ft.Text(
                                                    "BUAH",
                                                    size=34,
                                                    weight=ft.FontWeight.W_900,
                                                    color=PUTIH,
                                                    height=1.05,
                                                ),
                                                ft.Text(
                                                    "SAWIT",
                                                    size=34,
                                                    weight=ft.FontWeight.W_900,
                                                    color=ORANYE,
                                                    height=1.05,
                                                ),
                                            ],
                                        ),
                                        ft.Container(
                                            padding=ft.Padding(0, 16, 0, 16),
                                            content=ft.Row(
                                                alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                                controls=[
                                                    ft.GestureDetector(
                                                        content=card_coklat,
                                                        on_tap=lambda e: pilih_warna(
                                                            "coklat"
                                                        ),
                                                    ),
                                                    ft.GestureDetector(
                                                        content=card_oranye,
                                                        on_tap=lambda e: pilih_warna(
                                                            "oranye"
                                                        ),
                                                    ),
                                                    ft.GestureDetector(
                                                        content=card_hitam,
                                                        on_tap=lambda e: pilih_warna(
                                                            "hitam"
                                                        ),
                                                    ),
                                                ],
                                            ),
                                        ),
                                        # Slider brondolan
                                        ft.Column(
                                            spacing=2,
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            controls=[
                                                slider_text,
                                                txt_status,
                                                ft.Slider(
                                                    min=0,
                                                    max=20,
                                                    divisions=20,
                                                    value=0,
                                                    active_color=ORANYE,
                                                    inactive_color="#555555",
                                                    on_change=slider_changed,
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                            ),
                            ft.Container(height=20),
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=12,
                                controls=[
                                    tombol_solid("LANJUT DETEKSI", do_lanjut),
                                    ft.ElevatedButton(
                                        "KEMBALI",
                                        on_click=lambda e: navigate_back(),
                                        width=320,
                                        height=52,
                                        style=ft.ButtonStyle(
                                            bgcolor=PUTIH,
                                            color="#000000",
                                            shape=ft.RoundedRectangleBorder(radius=26),
                                        ),
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            ],
        )

    def build_hasil_view():
        warna, brondolan = state["warna"], state["brondolan"]
        is_matang = (warna == "oranye") and (brondolan >= 5)

        status_label = "MATANG" if is_matang else "MENTAH"
        card_color = HIJAU_MATANG if is_matang else "#3D1A1A"
        card_text_color = "#A8D5B5" if is_matang else "#D9A0A0"

        if is_matang:
            penjelasan = (
                "Buah sawit berwarna oranye dengan jumlah brondolan lebih dari 5 "
                "menunjukkan buah tersebut sudah matang dan siap untuk dipanen. "
                "Tanda-tanda kematangan terlihat jelas sehingga layak untuk dipanen."
            )
        elif warna == "oranye" and brondolan < 5:
            penjelasan = (
                f"Buah sawit berwarna oranye namun jumlah brondolan hanya {brondolan}, "
                "masih kurang dari 5. Buah belum cukup matang sehingga belum "
                "layak untuk dipanen."
            )
        elif warna == "coklat":
            penjelasan = (
                "Buah sawit yang berwarna cokelat dengan jumlah brondolan kurang dari 5 "
                "masih tergolong mentah, karena belum menunjukkan tanda-tanda kematangan "
                "yang cukup sehingga belum layak untuk dipanen."
            )
        else:
            penjelasan = (
                "Buah sawit berwarna hitam menunjukkan buah masih sangat muda dan "
                "belum matang sama sekali. Tidak layak untuk dipanen."
            )

        dot1_warna = (
            ORANYE if is_matang else ("#6B3A2A" if warna == "coklat" else "#2A2A2A")
        )
        dot1_label = (
            "ORANYE" if is_matang else ("COKLAT" if warna == "coklat" else "HITAM")
        )
        dot2_warna = "#C87941" if is_matang else "#8B5E3C"
        dot2_label = (
            f"LEBIH DARI {brondolan}"
            if is_matang
            else f"KURANG DARI {brondolan if brondolan > 0 else 5}"
        )
        gambar_src = "sawit_matang.png" if is_matang else "sawit_mentah.png"

        def dot_widget(warna_dot, label):
            return ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5,
                controls=[
                    ft.Container(
                        width=36,
                        height=36,
                        border_radius=18,
                        bgcolor=warna_dot,
                    ),
                    ft.Text(
                        label,
                        size=9,
                        color=card_text_color,
                        text_align=ft.TextAlign.CENTER,
                        weight=ft.FontWeight.W_700,
                        style=ft.TextStyle(letter_spacing=0.5),
                    ),
                ],
            )

        return ft.View(
            route="/hasil",
            padding=0,
            bgcolor=BG_DARK,
            controls=[
                ft.Container(
                    expand=True,
                    padding=ft.Padding(28, 52, 28, 36),
                    content=ft.Column(
                        expand=True,
                        spacing=0,
                        scroll=ft.ScrollMode.AUTO,
                        controls=[
                            logo_badge(),
                            ft.Container(height=22),
                            ft.Column(
                                spacing=0,
                                controls=[
                                    ft.Text(
                                        "HASIL",
                                        size=38,
                                        weight=ft.FontWeight.W_900,
                                        color=PUTIH,
                                        height=1.05,
                                    ),
                                    ft.Text(
                                        "IDENTIFIKASI",
                                        size=38,
                                        weight=ft.FontWeight.W_900,
                                        color=PUTIH,
                                        height=1.05,
                                    ),
                                    ft.Row(
                                        spacing=10,
                                        controls=[
                                            ft.Text(
                                                "BUAH",
                                                size=38,
                                                weight=ft.FontWeight.W_900,
                                                color=PUTIH,
                                                height=1.05,
                                            ),
                                            ft.Text(
                                                "SAWIT",
                                                size=38,
                                                weight=ft.FontWeight.W_900,
                                                color=ORANYE,
                                                height=1.05,
                                            ),
                                        ],
                                    ),
                                ],
                            ),
                            ft.Container(height=20),
                            ft.Container(
                                border_radius=20,
                                bgcolor=card_color,
                                clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                padding=ft.Padding(16, 16, 16, 20),
                                content=ft.Column(
                                    spacing=14,
                                    controls=[
                                        ft.Row(
                                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                            vertical_alignment=ft.CrossAxisAlignment.START,
                                            controls=[
                                                ft.Container(
                                                    width=130,
                                                    height=130,
                                                    border_radius=65,
                                                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                                    bgcolor=ft.Colors.with_opacity(
                                                        0.2, "#000000"
                                                    ),
                                                    image=ft.DecorationImage(
                                                        src=gambar_src,
                                                        fit=ft.BoxFit.COVER,
                                                    ),
                                                ),
                                                ft.Text(
                                                    status_label,
                                                    size=28,
                                                    weight=ft.FontWeight.W_900,
                                                    color=PUTIH,
                                                ),
                                            ],
                                        ),
                                        ft.Row(
                                            controls=[
                                                ft.Column(
                                                    spacing=16,
                                                    controls=[
                                                        ft.Row(
                                                            alignment=ft.MainAxisAlignment.CENTER,
                                                            spacing=24,
                                                            controls=[
                                                                dot_widget(
                                                                    dot1_warna,
                                                                    dot1_label,
                                                                ),
                                                                dot_widget(
                                                                    dot2_warna,
                                                                    dot2_label,
                                                                ),
                                                            ],
                                                        ),
                                                        ft.Text(
                                                            penjelasan,
                                                            size=11,
                                                            color=card_text_color,
                                                            width=180,
                                                        ),
                                                    ],
                                                )
                                            ],
                                        ),
                                    ],
                                ),
                            ),
                            ft.Container(height=28),
                            # ── Tombol kembali
                            ft.Container(
                                alignment=ft.Alignment(0, 0),
                                content=ft.Button(
                                    "KEMBALI",
                                    on_click=lambda e: navigate_back(),
                                    width=320,
                                    height=52,
                                    style=ft.ButtonStyle(
                                        bgcolor=PUTIH,
                                        color="#000000",
                                        shape=ft.RoundedRectangleBorder(radius=26),
                                        text_style=ft.TextStyle(
                                            size=14,
                                            weight=ft.FontWeight.W_700,
                                            letter_spacing=1.5,
                                        ),
                                    ),
                                ),
                            ),
                        ],
                    ),
                )
            ],
        )

    def navigate_to(screen: str):
        if screen == "splash":
            page.views.clear()
            page.views.append(build_splash_view())
        elif screen == "login":
            page.views.append(build_login_view())
        elif screen == "register":
            page.views.append(build_register_view())
        elif screen == "pilih_warna":
            state["warna"], state["brondolan"] = None, 0
            page.views.append(build_pilih_warna_view())
        elif screen == "hasil":
            page.views.append(build_hasil_view())
        page.update()

    def navigate_back():
        if len(page.views) > 1:
            page.views.pop()
            page.update()

    page.on_view_pop = lambda e: navigate_back()
    navigate_to("splash")


ft.run(main, assets_dir="assets")
