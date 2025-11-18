# AI Utari – Web AI Chat Assistant

![Tampilan Antarmuka](./image.png)

Aplikasi web sederhana berbasis **Flask** yang mengintegrasikan **Google Generative AI (Gemini)** untuk membantu menjawab pertanyaan pengguna melalui antarmuka mirip aplikasi chat AI (seperti ChatGPT / Copilot).

---

## Fitur Utama

- **Antarmuka chat modern**
  - Sidebar kiri: `New chat`, `Search chats`, `Library`.
  - Area utama kanan: judul *“What can I help with?”* dan kolom input besar.

- **Prompt bar mirip chat AI**
  - Kolom `Ask anything` di bagian bawah area konten.
  - Tombol kirim berbentuk bulat dengan ikon panah (▲).

- **Riwayat tanya–jawab**
  - Setiap pertanyaan yang dikirim akan tampil sebagai blok:
    - `Your question` – menampilkan pertanyaan pengguna.
    - `Answer` – menampilkan jawaban dari model Gemini.
  - Blok-blok ini tersusun dari atas ke bawah.

- **Library chat**
  - Tombol **New chat** akan:
    - Menyimpan sesi chat saat ini sebagai item baru di daftar **Library**.
    - Mengosongkan area hasil agar bisa memulai sesi baru.
  - Klik item di Library untuk memuat kembali seluruh tanya–jawab pada sesi tersebut.

- **Backend Flask + Google Gemini**
  - Endpoint `POST /generate` memanggil fungsi [generate_text(prompt)](cci:1://file:///c:/Users/UTARI/OneDrive/%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88/Utari/SMT_7/Web%20Software%20Tool/AI_utari/main.py:8:0-10:24) di [main.py](cci:7://file:///c:/Users/UTARI/OneDrive/%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88/Utari/SMT_7/Web%20Software%20Tool/AI_utari/main.py:0:0-0:0) menggunakan paket `google-generativeai`.

---

## Teknologi yang Digunakan

- **Backend**: Python, Flask
- **AI Model**: Google Generative AI (Gemini) via `google-generativeai`
- **Frontend**: HTML5, CSS3, JavaScript (vanilla)
- **Template Engine**: Jinja2 (melalui Flask `render_template`)

---

## Struktur Proyek

```text
AI_utari/
├─ app.py                 # Aplikasi Flask (routing utama)
├─ main.py                # Integrasi ke Google Gemini (generate_text)
├─ templates/
│  └─ index.html          # Tampilan web utama (UI chat)
├─ image.png              # Screenshot tampilan UI (dipakai di README)
└─ readme.md              # Dokumentasi proyek