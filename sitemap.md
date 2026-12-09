# Sitemap Website --- PT Panatek Mulya Sejahtera

> Dokumen struktur halaman dan konten website untuk acuan desain UI/UX,
> implementasi frontend, dan pengembangan CMS menggunakan Claude Code.
>
> **Legenda** - **Page**: halaman yang memiliki URL sendiri. -
> **Section**: kelompok konten di dalam halaman. - **Content /
> Element**: informasi atau elemen yang ditampilkan di dalam section. -
> **Template**: pola halaman yang digunakan kembali untuk beberapa
> konten.

------------------------------------------------------------------------

## 1. Ringkasan Struktur Website

### 1.1 Navigasi utama

  Menu                      URL                        Tipe
  ------------------------- -------------------------- ------
  Home                      `/`                        Page
  Tentang Kami              `/tentang-kami`            Page
  Produk                    `/produk`                  Page
  Dealer & Service Center   `/dealer-service-center`   Page
  Artikel                   `/artikel`                 Page
  Kontak                    `/kontak`                  Page

### 1.2 Halaman turunan / template

  Halaman          URL / Pola URL      Tipe
  ---------------- ------------------- ----------------------------
  Produk Detail    `/produk/[slug]`    Template, 6 halaman produk
  Artikel Detail   `/artikel/[slug]`   Template detail artikel

> Halaman detail produk dan artikel merupakan halaman turunan dari menu
> Produk dan Artikel, bukan menu navigasi utama.

### 1.3 Global component

-   Navbar
-   Footer
-   Tombol WhatsApp / CTA Minta Penawaran
-   Elemen navigasi dan tautan antarhalaman

------------------------------------------------------------------------

## 2. Sitemap Detail

## 2.1 Home

**URL:** `/`\
**Tujuan halaman:** Memperkenalkan PT Panatek Mulya Sejahtera,
menampilkan produk dan brand unggulan, membangun kepercayaan, serta
mengarahkan pengunjung untuk meminta penawaran.

### Struktur section

1.  **Hero Banner**
    -   H1: Supplier Peralatan Teknik & Aksesori Bangunan
    -   Tombol WhatsApp
    -   CTA Minta Penawaran
2.  **Trust Bar**
    -   Berdiri sejak 1978
    -   160+ dealer se-Indonesia
    -   6 kota service center
    -   12 armada pengiriman
3.  **2 Divisi Bisnis**
    -   Pengenalan dua divisi bisnis perusahaan
4.  **Brand Unggulan**
    -   RILON
    -   WEST LAKE
    -   NANTONG 999
    -   MAXTON
    -   ALPHA
    -   AZURA
    -   AVALON
5.  **Produk Unggulan**
    -   Daftar / highlight produk unggulan
6.  **Mengapa Pilih Panatek**
    -   Informasi keunggulan perusahaan
7.  **Dealer & Service Center**
    -   Ringkasan jaringan dealer dan service center
    -   Tautan ke halaman Dealer & Service Center
8.  **Artikel Terbaru**
    -   Preview artikel terbaru
    -   Tautan ke halaman Artikel dan Artikel Detail
9.  **FAQ Singkat**
    -   Pertanyaan umum beserta jawaban singkat
10. **CTA Minta Penawaran**
    -   Ajakan untuk menghubungi perusahaan atau meminta penawaran

------------------------------------------------------------------------

## 2.2 Tentang Kami

**URL:** `/tentang-kami`\
**Tujuan halaman:** Menjelaskan profil, sejarah, identitas, dan
jangkauan perusahaan.

### Struktur section

1.  **Profil Perusahaan**
    -   Pengenalan PT Panatek Mulya Sejahtera
2.  **Sejarah Perusahaan**
    -   1978: Toko di Glodok
    -   2003: PT Panatek didirikan
3.  **Visi & Misi**
    -   Visi perusahaan
    -   Misi perusahaan
4.  **Brand Principal & Brand Sendiri**
    -   Pengenalan brand principal
    -   Pengenalan brand milik sendiri
5.  **Kontribusi & Sponsor**
    -   Sponsor LKS SMK 2011--2016
6.  **Jangkauan Layanan**
    -   Informasi cakupan layanan perusahaan
7.  **Galeri & Kegiatan**
    -   Galeri kegiatan (halaman / galeri 2)
    -   Toko Glodok
    -   Armada & distribution center
8.  **CTA**
    -   Ajakan menghubungi perusahaan / meminta penawaran

------------------------------------------------------------------------

## 2.3 Produk

**URL:** `/produk`\
**Tujuan halaman:** Menyediakan katalog produk yang dapat ditelusuri
berdasarkan kategori dan brand.

### Struktur section

1.  **Intro Produk & Filter Kategori**
    -   Pengantar katalog produk
    -   Filter / navigasi kategori produk
2.  **Daftar Produk**
    -   RILON --- Mesin Las Inverter
    -   NANTONG 999 --- Mesin Las Trafo
    -   WEST LAKE --- Mesin Bor (ZWG-4)
    -   MAXTON --- Peralatan Teknik
    -   ALPHA, AZURA, AVALON --- Aksesori Bangunan
    -   KARCHER --- K 2.420 & WD 2 Filter Kit
3.  **Telusuri per Brand**
    -   Navigasi produk berdasarkan brand
4.  **Panduan Memilih Produk**
    -   Konten panduan memilih produk
5.  **FAQ Pembelian**
    -   Pertanyaan umum terkait pembelian produk
6.  **CTA Minta Penawaran**
    -   Ajakan meminta informasi harga atau penawaran produk

### Interaksi / navigasi

-   Pengunjung dapat menelusuri produk melalui kategori.
-   Pengunjung dapat menelusuri produk berdasarkan brand.
-   Setiap item produk mengarah ke halaman Produk Detail yang sesuai.

------------------------------------------------------------------------

## 2.4 Produk Detail

**URL:** `/produk/[slug]`\
**Tipe:** Template detail produk\
**Jumlah:** 6 halaman produk

**Tujuan halaman:** Menyajikan informasi produk secara lengkap dan
membantu pengunjung menghubungi perusahaan untuk mendapatkan penawaran.

### Struktur section

1.  **Banner & CTA**
    -   Nama / identitas produk
    -   Visual produk
    -   CTA Minta Penawaran
2.  **Deskripsi Produk**
    -   Penjelasan produk
    -   Fungsi dan kegunaan produk
3.  **Spesifikasi Teknis**
    -   Informasi spesifikasi produk
4.  **Keunggulan & Aplikasi**
    -   Keunggulan produk
    -   Aplikasi / penggunaan produk
5.  **Daftar Model / Varian**
    -   Pilihan model atau varian produk
6.  **Produk Terkait**
    -   Rekomendasi produk lain
7.  **Dealer Terdekat**
    -   Informasi dealer yang relevan / terdekat
8.  **CTA Minta Penawaran**
    -   Ajakan untuk meminta penawaran produk

------------------------------------------------------------------------

## 2.5 Dealer & Service Center

**URL:** `/dealer-service-center`\
**Tujuan halaman:** Menampilkan jaringan dealer, lokasi service center,
dan informasi layanan purna jual.

### Struktur section

1.  **Peta Dealer**
    -   Peta jaringan 160+ titik dealer
2.  **Service Center**
    -   Jakarta
    -   Bandung
    -   Pekanbaru
    -   Surabaya
    -   Bali
    -   Makassar
3.  **Pengiriman Jabodetabek**
    -   Informasi layanan pengiriman Jabodetabek
4.  **Garansi & Layanan Purna Jual**
    -   Informasi garansi
    -   Informasi layanan purna jual
5.  **Jadi Dealer Panatek**
    -   Informasi / ajakan kerja sama menjadi dealer
6.  **CTA**
    -   Ajakan menghubungi perusahaan

------------------------------------------------------------------------

## 2.6 Artikel

**URL:** `/artikel`\
**Tujuan halaman:** Menyediakan informasi, tips, dan panduan seputar
produk serta kebutuhan teknik.

### Struktur section

1.  **Kategori Artikel**
    -   Tips pengelasan
    -   Panduan memilih mesin
    -   Perawatan alat teknik
    -   Aksesori bangunan
2.  **Daftar Artikel**
    -   Daftar artikel berdasarkan kategori
    -   Setiap item artikel mengarah ke halaman Artikel Detail

------------------------------------------------------------------------

## 2.7 Artikel Detail

**URL:** `/artikel/[slug]`\
**Tipe:** Template detail artikel

**Tujuan halaman:** Menampilkan isi artikel secara lengkap dan
mengarahkan pembaca ke informasi atau produk yang relevan.

### Struktur section

1.  **Judul Artikel**
    -   H1
    -   Jawaban / ringkasan singkat
2.  **Daftar Isi**
    -   Navigasi ke bagian-bagian artikel
3.  **Konten Artikel**
    -   Isi dan pembahasan artikel
4.  **Rekomendasi Produk**
    -   Produk yang relevan dengan artikel
5.  **FAQ & Penulis**
    -   FAQ terkait artikel
    -   Informasi penulis

------------------------------------------------------------------------

## 2.8 Kontak

**URL:** `/kontak`\
**Tujuan halaman:** Menyediakan informasi kantor pusat dan kanal
komunikasi, serta memfasilitasi permintaan penawaran.

### Struktur section

1.  **Informasi Kantor Pusat**
    -   Alamat: Glodok, Jakarta Barat
2.  **Jam Operasional**
    -   Senin--Sabtu
3.  **Informasi Kontak**
    -   Nomor telepon
    -   Email
4.  **Kontak WhatsApp**
    -   Nomor / tautan WhatsApp
5.  **Lokasi Kantor**
    -   Tombol Lihat di Maps
6.  **Form Minta Penawaran**
    -   Nama & perusahaan
    -   Produk diminati
    -   Jumlah & kota tujuan
7.  **FAQ Umum**
    -   Pertanyaan umum terkait perusahaan dan layanan
8.  **Social Media**
    -   Tautan akun media sosial perusahaan

------------------------------------------------------------------------

## 3. Global Footer

**Penempatan:** Seluruh halaman website.

Konten footer: - Identitas / logo PT Panatek Mulya Sejahtera - Navigasi
halaman utama - Tautan Produk - Tautan Dealer & Service Center - Tautan
Artikel - Informasi kontak - Informasi kantor pusat - Social media

> Detail item footer dapat disesuaikan dengan konten final yang
> tersedia.

------------------------------------------------------------------------

## 4. Hubungan Antarhalaman

  Dari halaman      Elemen / aksi                  Menuju
  ----------------- ------------------------------ --------------------------
  Home              Menu Tentang Kami              Tentang Kami
  Home              Menu Produk                    Produk
  Home              Menu Dealer & Service Center   Dealer & Service Center
  Home              Menu Artikel                   Artikel
  Home              Menu Kontak                    Kontak
  Home              Produk Unggulan                Produk Detail terkait
  Home              Artikel Terbaru                Artikel Detail terkait
  Produk            Kartu produk                   Produk Detail
  Produk Detail     Produk Terkait                 Produk Detail lain
  Produk Detail     Dealer Terdekat                Dealer & Service Center
  Artikel           Kartu artikel                  Artikel Detail
  Artikel Detail    Rekomendasi Produk             Produk Detail
  Seluruh halaman   CTA Minta Penawaran            Kontak / kanal penawaran
  Seluruh halaman   WhatsApp                       WhatsApp perusahaan

------------------------------------------------------------------------

## 5. Catatan Implementasi untuk Claude Code

### 5.1 Prinsip implementasi

-   Gunakan dokumen ini sebagai acuan struktur halaman dan urutan
    section.
-   Pertahankan nama halaman, nama section, serta hierarki konten.
-   Jangan menghilangkan section yang tercantum tanpa persetujuan.
-   Halaman Produk Detail menggunakan satu template yang dapat digunakan
    untuk 6 data produk.
-   Halaman Artikel Detail menggunakan satu template dinamis untuk
    seluruh artikel.
-   Navbar dan Footer merupakan komponen global yang digunakan kembali.
-   Pastikan CTA dan hubungan antarhalaman berfungsi sesuai tabel
    navigasi.

### 5.2 Pemisahan konten dan tampilan

-   Struktur sitemap menentukan **halaman dan konten yang harus
    tersedia**.
-   Design system / `DESIGN.md` menentukan **visual, typography, warna,
    komponen, spacing, dan motion**.
-   Data produk, spesifikasi teknis, alamat, nomor kontak, dan informasi
    perusahaan harus menggunakan data yang diberikan.
-   Jangan membuat data produk, klaim perusahaan, testimoni,
    sertifikasi, atau informasi kontak yang belum tersedia.

### 5.3 Hal yang perlu dikonfirmasi

Informasi berikut belum dirinci dalam sitemap dan perlu menggunakan data
dari pemilik perusahaan: - Nama dan penjelasan masing-masing dari 2
divisi bisnis. - Rincian keunggulan perusahaan pada section Mengapa
Pilih Panatek. - Detail visi dan misi. - Detail jangkauan layanan. -
Data lengkap 160+ dealer dan 6 service center. - Spesifikasi teknis
masing-masing produk. - Nomor telepon, email, WhatsApp, alamat lengkap,
dan tautan Maps. - Daftar FAQ, artikel, serta akun social media.

------------------------------------------------------------------------

## 6. Checklist Kelengkapan Halaman

-   [ ] Home
-   [ ] Tentang Kami
-   [ ] Produk
-   [ ] Produk Detail --- 6 data produk
-   [ ] Dealer & Service Center
-   [ ] Artikel
-   [ ] Artikel Detail --- template dinamis
-   [ ] Kontak
-   [ ] Navbar global
-   [ ] Footer global
-   [ ] Seluruh CTA dan navigasi antarhalaman
-   [ ] Responsive desktop, tablet, dan mobile
