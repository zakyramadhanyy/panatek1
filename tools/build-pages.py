#!/usr/bin/env python3
"""Builds the Panatek subpages from the shared parts of index.html.

Run from the project root:  python3 tools/build-pages.py

The header, footer, icon sprite, WhatsApp button and slot script are copied from
index.html, so a change to the navigation or footer there reaches every page on the
next build. Page content lives in the data below. Pages are written as
<route>/index.html so the sitemap URLs (/kontak, /produk/rilon-...) work as-is.
Text marked data-placeholder is sample or pending content: open any page with
?placeholder to outline it.
"""
import html
import re
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / 'index.html').read_text(encoding='utf-8')
E = html.escape


# ---------------------------------------------------------------- shared parts
def cut(start, end):
    a = INDEX.index(start)
    b = INDEX.index(end, a) + len(end)
    return INDEX[a:b]


SPRITE = cut('<svg class="visually-hidden"', '\n  </svg>')
EXTRA_ICONS = {
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    'wrench': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    'flag': '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/>',
    'external': '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    'package': '<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"/><path d="M12 22V12"/><path d="m3.3 7 7.7 5 7.7-5"/>',
}
SPRITE = SPRITE.replace('\n  </svg>', ''.join(
    f'\n    <symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in EXTRA_ICONS.items()) + '\n  </svg>')

HEADER = cut('<header class="site-header" data-header>', '</header>').replace('src="assets/', 'src="/assets/')
HEADER = HEADER.replace(' aria-current="page"', '')
FOOTER = cut('<footer class="site-footer">', '</footer>').replace('src="assets/', 'src="/assets/')
WA_FLOAT = re.search(r'  <a class="wa-float".*?</a>', INDEX).group(0)
WA_FLOAT = WA_FLOAT.replace('href="#penawaran"', 'href="/kontak#form-penawaran"')
SLOT_SCRIPT = re.search(r'  <script>window\.hallmarkSlots.*?</script>', INDEX, re.S).group(0)

NAV_HREF = {'tentang': '/tentang-kami', 'dealer': '/dealer-service-center', 'artikel': '/artikel', 'kontak': '/kontak'}


def header_for(current):
    h = HEADER
    if current in NAV_HREF:
        h = h.replace(f'<li><a href="{NAV_HREF[current]}">', f'<li><a href="{NAV_HREF[current]}" aria-current="page">', 1)
    if current == 'produk':
        h = h.replace('class="nav__drop-toggle"', 'class="nav__drop-toggle is-current"', 1)
    return h


# ---------------------------------------------------------------- images & credits
# base: ([(file suffix, srcset width)], intrinsic width, intrinsic height)
IMG = {
    'hero': ([('900', 900), ('1440', 1440), ('2560', 2560)], 2560, 1706),
    'slide-las': ([('900', 900), ('1440', 1440), ('2560', 2560)], 2560, 1708),
    'slide-bangunan': ([('900', 900), ('1440', 1440), ('2560', 2560)], 2560, 1708),
    'armada': ([('800', 800), ('1600', 1600)], 1600, 900),
    'gudang': ([('800', 800), ('1600', 1600)], 1600, 1246),
    'glodok': ([('800', 800), ('1600', 1600)], 1600, 2133),
    'artikel-las': ([('800', 800), ('1600', 1600)], 1600, 1200),
    'cta-percikan': ([('800', 800), ('1600', 1600)], 1600, 1722),
    'divisi-teknik': ([('800', 800), ('1600', 1600)], 1600, 1200),
    'divisi-bangunan': ([('800', 800), ('1600', 1600)], 1600, 1200),
    'artikel-bor': ([('640', 640), ('1200', 1200)], 1200, 800),
    'artikel-elektroda': ([('640', 640), ('1200', 1200)], 1200, 900),
    'keunggulan-vokasi': ([('640', 640), ('1200', 1200)], 1200, 900),
    'tentang': ([('640', 640), ('1200', 1200)], 1200, 750),
    'kategori-bor': ([('640', 640), ('1200', 1200)], 1200, 1797),
    'produk-rilon': ([('640', 640), ('1200', 1200)], 1200, 1500),
    'produk-nantong': ([('640', 640), ('1200', 1200)], 1200, 867),
    'produk-westlake': ([('640', 640), ('1200', 1200)], 1200, 1791),
    'produk-perkakas': ([('640', 640), ('1200', 1200)], 1200, 900),
    'produk-engsel': ([('640', 640), ('1200', 1200)], 1200, 899),
    'produk-pressure': ([('640', 640), ('1200', 1000)], 1000, 750),
}
C = 'https://commons.wikimedia.org/wiki/File:'
CREDITS = {
    'hero': ('Luis E. Rios Calderon, U.S. Air Force', 'domain publik', C + 'Making_sparks_for_parts_(8625884).jpg'),
    'slide-las': ('Newfoundlandguy', 'CC BY-SA 4.0', C + 'Welding_pipe.jpg'),
    'slide-bangunan': ('SSJF01', 'CC0', C + 'Steel_frame_building_under_construction_in_Taiwan.jpg'),
    'armada': ('オーバードライブ83', 'CC BY-SA 4.0', C + '2020_Mitsubishi_Fuso_Colt_Diesel_FE_74_HD_K_3.9_(20201212)_01.jpg'),
    'gudang': ('Axisadman', 'CC BY-SA 3.0', C + 'Modern_warehouse_with_pallet_rack_storage_system.jpg'),
    'glodok': ('RasyaAbhirama13', 'CC BY-SA 3.0', C + 'Gateway_to_Glodok_Chinatown,_Jakarta.jpg'),
    'artikel-las': ('Weldscientist', 'CC BY-SA 4.0', C + 'Migpipe.jpg'),
    'cta-percikan': ('Steve Jurvetson', 'CC BY 2.0', C + 'Welding_Sparks_(3843951412).jpg'),
    'divisi-teknik': ('Prowelder87', 'CC BY-SA 4.0', C + 'Mig_Welding_Overhead.jpg'),
    'divisi-bangunan': ('PortlandAppraisalBlog', 'CC BY-SA 4.0', C + 'Construction_worker_on_steel_framing_of_hollywoodHUB_at_Hollywood_Transit_Center,_Portland,_Oregon_(January_2026).jpg'),
    'artikel-bor': ('LHOON', 'CC BY-SA 2.5', C + 'Drillpress.jpg'),
    'artikel-elektroda': ('Prowelder87', 'CC BY-SA 4.0', C + 'Shielded_Metal_Arc_Welding_.jpg'),
    'keunggulan-vokasi': ('FBenjr123', 'CC BY-SA 4.0', C + 'Baliwagenyo_welder_with_green_hard_hat_working_atop_a_petrol_station_metal_structure_01.jpg'),
    'tentang': ('George Chernilevsky', 'domain publik', C + 'Drill_bits_2017_G1.jpg'),
    'kategori-bor': ('Shixart1985', 'CC BY 2.0', C + 'Worker_uses_a_drill_press_in_a_workshop_to_create_holes_in_metal_plates_for_a_project.jpg'),
    'produk-rilon': ('Andshel', 'CC BY-SA 4.0', C + '%D0%98%D0%BD%D0%B2%D0%B5%D1%80%D1%82%D0%BE%D1%80%D0%BD%D1%8B%D0%B5_%D1%81%D0%B2%D0%B0%D1%80%D0%BE%D1%87%D0%BD%D1%8B%D0%B5_%D0%B0%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%8B.JPG'),
    'produk-nantong': ('Claudio Nardi', 'CC BY-SA 3.0', C + 'SMAW_welding_machine-2.jpg'),
    'produk-westlake': ('Reggie Alvey', 'CC BY-SA 3.0', C + 'Drill_press.webp'),
    'produk-perkakas': ('Wilfredo Rodríguez', 'CC0', C + 'Hand-tool_set_with_bits_and_accessories_arranged_on_a_white_surface..jpg'),
    'produk-engsel': ('Tony Webster', 'CC BY 2.0', C + 'Closet_Door_Hinge,_Soft-Close_(46195408205).jpg'),
    'produk-pressure': ('Mosatsu', 'CC BY-SA 4.0', C + 'Karcher_pressure_washer_K_MINI.webp'),
}
USED = []  # images used on the page being built, in order


def pic(base, alt='', sizes='100vw', pos=None, priority=False):
    sets, w, h = IMG[base]
    USED.append(base)
    srcset = ', '.join(f'/assets/img/{base}-{s}.jpg {d}w' for s, d in sets)
    src = f'/assets/img/{base}-{sets[1][0] if len(sets) > 2 else sets[0][0]}.jpg'
    load = 'fetchpriority="high" decoding="async"' if priority else 'loading="lazy" decoding="async"'
    style = f' style="object-position: {pos}"' if pos else ''
    return f'<img src="{src}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {load}{style}>'


def credits_line(uses_map):
    seen, parts = set(), []
    for base in USED:
        if base in seen or base not in CREDITS:
            continue
        seen.add(base)
        who, lic, url = CREDITS[base]
        parts.append(f'<a href="{url}">{E(who)}</a> ({lic})')
    line = 'Foto sementara dari Wikimedia Commons: ' + '; '.join(parts) + '.'
    if uses_map:
        line += ' Peta: Leaflet, data &copy; kontributor <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>.'
    return line


# ---------------------------------------------------------------- small helpers
def icon(name, cls='icon'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


WELL = '<span class="btn__icon" aria-hidden="true"><svg class="icon"><use href="#i-arrow-up-right"/></svg></span>'
ARROW = icon('arrow-right')
WA = icon('whatsapp', 'icon icon--fill')


def quote_url(produk=None):
    q = f'?produk={urllib.parse.quote(produk)}' if produk else ''
    return f'/kontak{q}#form-penawaran'


def breadcrumb(trail):
    items = []
    for i, (label, href) in enumerate(trail):
        if i == len(trail) - 1:
            items.append(f'<li><span aria-current="page">{label}</span></li>')
        else:
            items.append(f'<li><a href="{href}">{label}</a></li>')
    return '<nav class="breadcrumb" aria-label="Breadcrumb"><ol>' + ''.join(items) + '</ol></nav>'


def page_hero(trail, title, lead, image, alt, slot_alt, actions='', pos='50% 50%', variant=''):
    acts = f'\n          <div class="page-hero__actions">{actions}</div>' if actions else ''
    cls = f'page-hero {variant}'.strip()
    return f'''    <section class="{cls}" aria-labelledby="page-title" data-hero>
      <figure class="page-hero__media" data-slot="page-hero" data-alt="{E(slot_alt)}">
        {pic(image, alt, '100vw', pos, priority=True)}
      </figure>
      <div class="page-hero__scrim" aria-hidden="true"></div>
      <div class="container page-hero__inner">
        {breadcrumb(trail)}
        <h1 id="page-title">{title}</h1>
        <p class="lead page-hero__lead">{lead}</p>{acts}
      </div>
    </section>
'''


def head_center(title, lead='', hid=None, extra=''):
    idattr = f' id="{hid}"' if hid else ''
    lead_html = f'\n          <p class="lead">{lead}</p>' if lead else ''
    return f'''        <div class="head-center" data-reveal>
          <h2{idattr}>{title}</h2>{lead_html}{extra}
        </div>
'''


def split_head(title, lead='', hid=None, aside_extra=''):
    idattr = f' id="{hid}"' if hid else ''
    return f'''        <div class="split-head" data-reveal>
          <h2{idattr}>{title}</h2>
          <div class="split-head__aside">
            {f'<p class="lead">{lead}</p>' if lead else ''}{aside_extra}
          </div>
        </div>
'''


def faq(items, hid, title='Pertanyaan yang sering diajukan', lead='Belum terjawab? Tanyakan langsung lewat WhatsApp.', band=False):
    rows = '\n'.join(f'''          <details class="faq-item">
            <summary>{q}<span class="faq-item__icon" aria-hidden="true"><svg class="icon"><use href="#i-plus"/></svg></span></summary>
            <div class="faq-item__body"><p>{a}</p></div>
          </details>''' for q, a in items)
    return f'''    <section class="section{' band' if band else ''} faq" id="{hid}" aria-labelledby="{hid}-title">
      <div class="container faq__grid">
        <div class="faq__head" data-reveal>
          <h2 id="{hid}-title">{title}</h2>
          <p class="lead">{lead}</p>
          <a class="link-arrow" href="/kontak" data-wa>Chat WhatsApp {ARROW}</a>
        </div>
        <div class="faq__list" data-placeholder="faq" data-reveal style="--i: 1">
{rows}
        </div>
      </div>
    </section>
'''


def cta(title='Kirim kebutuhan Anda, kami siapkan penawarannya', lead='Cukup sebutkan produk, jumlah, dan kota tujuan Anda.', produk=None):
    return f'''    <section class="section-panel penawaran" id="penawaran" aria-labelledby="penawaran-title">
      <div class="panel panel--dark penawaran__panel">
        <figure class="penawaran__media" data-slot="penawaran" data-alt="Foto asli Panatek: detail percikan las atau tim gudang menyiapkan pesanan">
          {pic('cta-percikan', '', '100vw')}
        </figure>
        <div class="penawaran__scrim" aria-hidden="true"></div>
        <div class="container penawaran__inner" data-reveal>
          <h2 id="penawaran-title">{title}</h2>
          <p class="lead">{lead}</p>
          <div class="penawaran__actions">
            <a class="btn btn--accent" href="{quote_url(produk)}">Minta Penawaran {WELL}</a>
            <a class="btn btn--ghost-light" href="/kontak" data-wa>{WA}Chat WhatsApp</a>
          </div>
        </div>
      </div>
    </section>
'''


def fill(text):
    return f'<span class="fill" data-placeholder="data-menyusul">{text}</span>'


# ---------------------------------------------------------------- data
CITIES = [
    ('Pekanbaru', 'Riau', 'WIB'), ('Jakarta', 'DKI Jakarta', 'WIB'), ('Bandung', 'Jawa Barat', 'WIB'),
    ('Surabaya', 'Jawa Timur', 'WIB'), ('Bali', 'Bali', 'WITA'), ('Makassar', 'Sulawesi Selatan', 'WITA'),
]

# DUMMY: contoh data kontak dan alamat untuk tata letak. Ganti dengan data resmi sebelum situs terbit.
DUMMY = {
    'alamat': 'Jl. Contoh Raya No. 12, Glodok, Taman Sari, Jakarta Barat 11120',
    'jam': ['Senin sampai Jumat, 08.00 sampai 17.00', 'Sabtu, 08.00 sampai 14.00'],
    'telepon': '(021) 0000 0000',
    'email': 'info@panatek.co.id',
    'whatsapp': '0812 0000 0000',
    'service': {
        'Pekanbaru': ('Jl. Contoh Sudirman No. 8, Pekanbaru', '(0761) 000 000'),
        'Jakarta': ('Jl. Contoh Raya No. 12, Glodok, Jakarta Barat', '(021) 0000 0000'),
        'Bandung': ('Jl. Contoh Soekarno Hatta No. 21, Bandung', '(022) 0000 0000'),
        'Surabaya': ('Jl. Contoh Rungkut No. 5, Surabaya', '(031) 0000 0000'),
        'Bali': ('Jl. Contoh Bypass Ngurah Rai No. 17, Denpasar', '(0361) 000 000'),
        'Makassar': ('Jl. Contoh Perintis No. 9, Makassar', '(0411) 000 000'),
    },
    'sc_jam': 'Senin sampai Sabtu, 08.00 sampai 16.00',
    'dealers': [('Dealer Mitra Teknik', 'Jakarta Utara'), ('Toko Teknik Sejahtera', 'Bekasi'), ('Dealer Mitra Las', 'Bandung'),
                ('Toko Bangunan Mandiri', 'Semarang'), ('Dealer Teknik Nusantara', 'Medan'), ('Toko Mesin Jaya', 'Balikpapan')],
    'garansi': [('Mesin las dan mesin bor', '12 bulan untuk kerusakan pabrik'), ('Peralatan teknik', '6 bulan untuk cacat produksi'),
                ('Aksesori bangunan', 'Mengikuti ketentuan tiap brand'), ('Syarat klaim', 'Kartu garansi dan bukti pembelian')],
    'sosmed': [('si-instagram', 'Instagram', '@panatek.id'), ('si-facebook', 'Facebook', 'Panatek Mulya Sejahtera'),
               ('si-youtube', 'YouTube', 'Panatek Indonesia'), ('si-tiktok', 'TikTok', '@panatek.id')],
}


PRODUCTS = [
    dict(slug='rilon-mesin-las-inverter', name='Mesin Las Inverter', brand='RILON', logo=('rilon', 233, 96),
         h1='Mesin Las Inverter RILON', img='produk-rilon', pos='50% 55%', cats=['mesin-las'], cat='Mesin las',
         brands=['rilon'], value='Mesin las inverter', line='Untuk pengelasan di bengkel dan workshop.',
         lead='Mesin las inverter untuk las elektroda di bengkel, workshop, dan proyek.',
         desc=['Mesin las inverter mengubah listrik dari jaringan menjadi arus las yang stabil melalui rangkaian elektronik, sehingga bodinya ringkas dan mudah dipindahkan.',
               'Mesin jenis ini umum dipakai untuk pekerjaan las elektroda sehari-hari, dari perbaikan di bengkel hingga pekerjaan di lokasi proyek.'],
         fungsi=['Pengelasan elektroda (las listrik)', 'Perbaikan dan perawatan di bengkel', 'Pekerjaan las yang berpindah lokasi'],
         specs=['Tegangan input', 'Rentang arus las', 'Diameter elektroda', 'Duty cycle', 'Dimensi', 'Berat'], known={},
         aplikasi=['Fabrikasi pagar, kanopi, dan teralis', 'Perbaikan rangka dan konstruksi ringan', 'Pekerjaan las di lokasi proyek'],
         models=[], related=['nantong-999-mesin-las-trafo', 'west-lake-mesin-bor-zwg-4', 'maxton-peralatan-teknik']),
    dict(slug='nantong-999-mesin-las-trafo', name='Mesin Las Trafo', brand='NANTONG 999', logo=None,
         h1='Mesin Las Trafo NANTONG 999', img='produk-nantong', pos='60% 40%', cats=['mesin-las'], cat='Mesin las',
         brands=['nantong-999'], value='Mesin las trafo', line='Untuk pengelasan dengan elektroda.',
         lead='Mesin las trafo untuk pengelasan elektroda di bengkel tetap.',
         desc=['Mesin las trafo menurunkan tegangan listrik dengan transformator untuk menghasilkan arus las. Konstruksinya sederhana dan umum dipakai menetap di bengkel.',
               'Pilihan ini cocok bila mesin lebih banyak dipakai di satu lokasi untuk pekerjaan las elektroda.'],
         fungsi=['Pengelasan elektroda (las listrik)', 'Pemakaian menetap di bengkel', 'Pekerjaan fabrikasi logam'],
         specs=['Tegangan input', 'Rentang arus las', 'Diameter elektroda', 'Duty cycle', 'Dimensi', 'Berat'], known={},
         aplikasi=['Fabrikasi konstruksi baja', 'Pekerjaan las di bengkel tetap', 'Perbaikan alat dan mesin'],
         models=[], related=['rilon-mesin-las-inverter', 'maxton-peralatan-teknik', 'west-lake-mesin-bor-zwg-4']),
    dict(slug='west-lake-mesin-bor-zwg-4', name='Mesin Bor ZWG-4', brand='WEST LAKE', logo=('westlake', 400, 198),
         h1='Mesin Bor WEST LAKE ZWG-4', img='produk-westlake', pos='50% 35%', cats=['mesin-bor', 'peralatan-teknik'], cat='Mesin bor',
         brands=['westlake'], value='Mesin bor ZWG-4', line='Mesin bor untuk kebutuhan bengkel.',
         lead='Mesin bor model ZWG-4 untuk kebutuhan pengeboran di bengkel.',
         desc=['Mesin bor WEST LAKE model ZWG-4 dipakai untuk membuat lubang yang presisi pada pekerjaan bengkel.',
               'Pilih kecepatan putar dan mata bor sesuai jenis material agar lubang rapi dan mata bor lebih awet.'],
         fungsi=['Pengeboran logam dan material bengkel', 'Pembuatan lubang presisi', 'Pekerjaan fabrikasi dan perbaikan'],
         specs=['Model', 'Daya motor', 'Kapasitas pengeboran', 'Kecepatan putar', 'Dimensi', 'Berat'], known={'Model': 'ZWG-4'},
         aplikasi=['Bengkel fabrikasi dan bubut', 'Pembuatan komponen dan rangka', 'Perawatan mesin dan peralatan'],
         models=[('ZWG-4', 'Mesin bor WEST LAKE')], related=['maxton-peralatan-teknik', 'rilon-mesin-las-inverter', 'nantong-999-mesin-las-trafo']),
    dict(slug='maxton-peralatan-teknik', name='Peralatan Teknik', brand='MAXTON', logo=None,
         h1='Peralatan Teknik MAXTON', img='produk-perkakas', pos='50% 50%', cats=['peralatan-teknik'], cat='Peralatan teknik',
         brands=['maxton'], value='Peralatan teknik', line='Perkakas tangan untuk bengkel dan proyek.',
         lead='Perkakas dan peralatan teknik untuk kebutuhan bengkel, proyek, dan toko bangunan.',
         desc=['Peralatan teknik MAXTON melengkapi kebutuhan kerja harian di bengkel dan proyek.',
               'Rincian jenis perkakas yang tersedia dapat ditanyakan melalui permintaan penawaran.'],
         fungsi=['Perawatan dan perbaikan', 'Pekerjaan instalasi', 'Kebutuhan kerja harian di bengkel'],
         specs=['Jenis produk', 'Material', 'Ukuran', 'Isi kemasan'], known={},
         aplikasi=['Bengkel dan workshop', 'Pekerjaan instalasi di proyek', 'Stok toko bangunan dan dealer'],
         models=[], related=['west-lake-mesin-bor-zwg-4', 'alpha-azura-avalon-aksesori-bangunan', 'rilon-mesin-las-inverter']),
    dict(slug='alpha-azura-avalon-aksesori-bangunan', name='Aksesori Bangunan', brand='ALPHA, AZURA, AVALON', logo=None,
         h1='Aksesori Bangunan ALPHA, AZURA, AVALON', img='produk-engsel', pos='50% 50%', cats=['aksesori-bangunan'], cat='Aksesori bangunan',
         brands=['alpha', 'azura', 'avalon'], value='Aksesori bangunan', line='Pelengkap proyek konstruksi dan renovasi.',
         lead='Aksesori bangunan dari tiga brand untuk proyek konstruksi dan renovasi.',
         desc=['Aksesori bangunan dari brand ALPHA, AZURA, dan AVALON melengkapi pekerjaan konstruksi dan renovasi.',
               'Sebutkan jenis, ukuran, dan jumlah yang Anda butuhkan saat meminta penawaran.'],
         fungsi=['Pelengkap pintu, jendela, dan furnitur', 'Proyek renovasi', 'Pembangunan gedung baru'],
         specs=['Jenis produk', 'Material', 'Finishing', 'Ukuran'], known={},
         aplikasi=['Renovasi rumah dan kantor', 'Pembangunan gedung baru', 'Stok toko bangunan'],
         models=[('ALPHA', 'Brand aksesori bangunan'), ('AZURA', 'Brand aksesori bangunan'), ('AVALON', 'Brand aksesori bangunan')],
         related=['maxton-peralatan-teknik', 'karcher-k2420-wd2-filter-kit', 'west-lake-mesin-bor-zwg-4']),
    dict(slug='karcher-k2420-wd2-filter-kit', name='Pembersih Bertekanan K 2.420', brand='KARCHER', logo=None,
         h1='KARCHER K 2.420 &amp; WD 2 Filter Kit', img='produk-pressure', pos='50% 55%', cats=['pembersih'], cat='Pembersih',
         brands=['karcher'], value='Pembersih bertekanan K 2.420 dan WD 2 Filter Kit', line='Beserta WD 2 Filter Kit.',
         lead='Pembersih bertekanan K 2.420 dan WD 2 Filter Kit untuk area kerja.',
         desc=['KARCHER K 2.420 adalah pembersih bertekanan untuk membersihkan area kerja, kendaraan, dan peralatan.',
               'Panatek juga memasok WD 2 Filter Kit. Rincian tiap model dapat ditanyakan melalui permintaan penawaran.'],
         fungsi=['Membersihkan area kerja dan lantai', 'Membersihkan kendaraan dan peralatan', 'Perawatan area luar ruangan'],
         specs=['Model', 'Tekanan kerja', 'Daya', 'Debit air', 'Dimensi', 'Berat'], known={'Model': 'K 2.420 dan WD 2 Filter Kit'},
         aplikasi=['Bengkel dan area servis', 'Gudang dan area produksi', 'Perawatan fasad dan halaman'],
         models=[('K 2.420', 'Pembersih bertekanan'), ('WD 2 Filter Kit', 'Perlengkapan KARCHER')],
         related=['maxton-peralatan-teknik', 'alpha-azura-avalon-aksesori-bangunan', 'rilon-mesin-las-inverter']),
]
P = {p['slug']: p for p in PRODUCTS}

CATEGORIES = [('mesin-las', 'Mesin las'), ('mesin-bor', 'Mesin bor'), ('peralatan-teknik', 'Peralatan teknik'),
              ('aksesori-bangunan', 'Aksesori bangunan'), ('pembersih', 'Pembersih')]
BRANDS_LOGO = [('yamato', 'YAMATO', 640, 205), ('rilon', 'RILON', 233, 96), ('westlake', 'WEST LAKE', 400, 198)]
BRANDS_TEXT = [('nantong-999', 'NANTONG 999'), ('maxton', 'MAXTON'), ('alpha', 'ALPHA'), ('azura', 'AZURA'), ('avalon', 'AVALON'), ('karcher', 'KARCHER')]


def product_card(p, i=0, listing=False):
    attrs = f' data-filter-item data-kategori="{" ".join(p["cats"])}" data-brand="{" ".join(p["brands"])}"' if listing else ''
    brand_meta = f'\n              <p class="product-card__brand">{p["brand"]}</p>' if listing else ''
    href = f'/produk/{p["slug"]}/'
    return f'''          <li class="product-card" data-reveal style="--i: {i % 3}"{attrs}>
            <figure class="product-card__media" data-slot="produk-{p['slug']}" data-alt="Foto studio {E(p['name'].lower())} {E(p['brand'])} di latar bersih">
              {pic(p['img'], '', '(min-width: 60rem) 30vw, (min-width: 40rem) 45vw, 100vw', p['pos'])}
            </figure>
            <div class="product-card__body">
              <h3 class="product-card__name"><a href="{href}">{p['name']}</a></h3>{brand_meta}
              <p class="product-card__line">{p['line']}</p>
              <div class="product-card__actions">
                <a class="link-arrow" href="{href}">Lihat Detail {ARROW}</a>
                <a class="product-card__ask" href="{quote_url(p['value'])}" data-produk="{p['value']}">Tanya Harga</a>
              </div>
            </div>
          </li>'''


ARTICLES = [
    dict(slug='mengatur-arus-las-inverter-pelat-tipis', cat='tips-pengelasan', catlabel='Tips pengelasan', img='artikel-las', pos='50% 45%',
         alt='Welder berhelm mengelas sambungan pipa baja dengan las MIG',
         title='Mengatur arus mesin las inverter untuk pelat tipis',
         summary='Untuk pelat tipis, pakai elektroda berdiameter kecil, mulai dari arus rendah, dan las secara bertahap agar pelat tidak bolong atau melengkung.',
         sections=[
             ('Mengapa pelat tipis mudah bolong', ['Pelat tipis cepat menyerap panas. Bila arus terlalu tinggi, logam meleleh tembus sehingga pelat bolong, dan panas yang menumpuk membuat pelat melengkung.']),
             ('Pilih diameter elektroda yang sesuai', ['Elektroda berdiameter kecil membutuhkan arus lebih rendah, sehingga panas lebih mudah dikendalikan. Jadikan rentang arus yang tertera pada kemasan elektroda sebagai acuan awal.']),
             ('Atur arus secara bertahap', ['Mulai dari batas bawah rentang arus dan lakukan uji las pada potongan pelat sisa. Naikkan arus sedikit demi sedikit sampai busur stabil dan rigi las terlihat merata.']),
             ('Gunakan teknik las bertahap', ['Buat las pendek yang berjarak, lalu isi celahnya setelah area sebelumnya sedikit dingin. Cara ini mengurangi panas berlebih dan menjaga pelat tetap rata.']),
             ('Utamakan keselamatan kerja', ['Gunakan helm las, sarung tangan, dan pakaian kerja tertutup. Pastikan area kerja berventilasi baik dan bebas dari bahan mudah terbakar.']),
         ],
         faq=[('Berapa arus yang tepat untuk pelat 1 mm?', 'Tidak ada satu angka yang cocok untuk semua kondisi. Gunakan elektroda berdiameter kecil, mulai dari arus terendah yang masih membuat busur stabil, lalu uji pada potongan sisa.'),
              ('Apakah mesin las inverter bisa dipakai untuk pelat tipis?', 'Bisa, selama mesin dapat diatur pada arus rendah. Periksa rentang arus pada spesifikasi mesin sebelum membeli.')],
         recommend=['rilon-mesin-las-inverter', 'nantong-999-mesin-las-trafo', 'maxton-peralatan-teknik']),
    dict(slug='memilih-mesin-las-inverter-atau-trafo', cat='panduan-memilih-mesin', catlabel='Panduan memilih mesin', img='artikel-elektroda', pos='50% 40%',
         alt='Welder berhelm las otomatis mengelas dengan elektroda di luar ruangan',
         title='Mesin las inverter atau trafo, mana yang sesuai pekerjaan Anda?',
         summary='Pilih mesin las inverter bila Anda butuh mesin yang ringan dan mudah dipindah. Pilih mesin las trafo bila mesin lebih sering dipakai menetap. Sesuaikan juga dengan daya listrik di lokasi kerja.',
         sections=[
             ('Perbedaan cara kerja', ['Mesin las trafo menurunkan tegangan listrik dengan transformator berukuran besar. Mesin las inverter memakai rangkaian elektronik untuk mengolah listrik, sehingga komponennya jauh lebih kecil.']),
             ('Bobot dan mobilitas', ['Mesin las inverter umumnya lebih ringan dan ringkas, sehingga cocok untuk pekerjaan yang berpindah lokasi. Mesin las trafo lebih berat dan biasanya ditempatkan menetap di bengkel.']),
             ('Kebutuhan daya listrik', ['Untuk arus las yang sama, mesin las inverter umumnya lebih hemat daya dibanding mesin las trafo. Periksa kapasitas listrik di lokasi kerja sebelum menentukan pilihan.']),
             ('Ketahanan dan perawatan', ['Mesin las trafo berkonstruksi sederhana. Mesin las inverter perlu dijaga dari debu, kelembapan, dan tegangan listrik yang tidak stabil agar rangkaian elektroniknya awet.']),
             ('Ringkasan memilih', ['Sering berpindah lokasi atau daya listrik terbatas: pertimbangkan mesin las inverter. Bengkel tetap dengan pemakaian rutin di satu tempat: pertimbangkan mesin las trafo.']),
         ],
         faq=[('Apakah mesin las inverter bisa dipakai dengan genset?', 'Bisa, selama kapasitas dan kestabilan tegangan genset sesuai kebutuhan mesin. Periksa spesifikasi mesin dan genset terlebih dahulu.'),
              ('Mana yang lebih cocok untuk bengkel kecil?', 'Tergantung pola kerja. Bila mesin sering dibawa ke lokasi pelanggan, mesin las inverter lebih praktis. Bila selalu dipakai di bengkel, mesin las trafo bisa menjadi pilihan.')],
         recommend=['rilon-mesin-las-inverter', 'nantong-999-mesin-las-trafo', 'maxton-peralatan-teknik']),
    dict(slug='merawat-mesin-bor-agar-presisi', cat='perawatan-alat-teknik', catlabel='Perawatan alat teknik', img='artikel-bor', pos='45% 50%',
         alt='Operator berseragam kerja menggunakan mesin bor duduk di bengkel',
         title='Merawat mesin bor agar tetap presisi',
         summary='Bersihkan serpihan setelah dipakai, lumasi bagian yang bergerak secara berkala, dan periksa chuck serta sabuk agar mesin bor tetap presisi.',
         sections=[
             ('Bersihkan setelah dipakai', ['Serpihan logam dan debu yang menumpuk bisa mengganggu gerak spindle dan meja kerja. Bersihkan mesin setiap selesai bekerja, terutama di sekitar meja dan chuck.']),
             ('Lumasi bagian yang bergerak', ['Lumasi spindle, kolom, dan bagian bergerak lainnya sesuai petunjuk buku manual. Pelumasan yang cukup membuat gerakan halus dan mengurangi keausan.']),
             ('Periksa chuck dan mata bor', ['Pastikan chuck mencengkeram mata bor dengan kuat dan lurus. Mata bor yang tumpul membebani motor dan membuat lubang tidak presisi, jadi asah atau ganti bila perlu.']),
             ('Periksa sabuk dan kecepatan putar', ['Sabuk yang kendur membuat putaran slip. Sesuaikan kecepatan putar dengan jenis material dan diameter lubang yang dikerjakan.']),
             ('Simpan di tempat yang kering', ['Kelembapan memicu karat pada meja dan kolom. Tutup mesin saat tidak dipakai dan simpan di ruangan yang kering.']),
         ],
         faq=[('Seberapa sering mesin bor perlu dilumasi?', 'Ikuti jadwal pada buku manual mesin. Frekuensinya bergantung pada intensitas pemakaian.'),
              ('Apa tanda mata bor sudah tumpul?', 'Pengeboran terasa berat, muncul bunyi atau panas berlebih, dan hasil lubang kasar. Saat itu mata bor perlu diasah atau diganti.')],
         recommend=['west-lake-mesin-bor-zwg-4', 'maxton-peralatan-teknik', 'karcher-k2420-wd2-filter-kit']),
    dict(slug='memilih-aksesori-bangunan-renovasi', cat='aksesori-bangunan', catlabel='Aksesori bangunan', img='produk-engsel', pos='50% 50%',
         alt='Engsel kabinet baja terpasang pada pintu kayu',
         title='Memilih aksesori bangunan untuk proyek renovasi',
         summary='Pilih aksesori sesuai fungsi, beban, dan lokasi pemasangan. Ukur sebelum membeli dan pilih material yang tahan terhadap kondisi lingkungannya.',
         sections=[
             ('Mulai dari fungsi dan beban', ['Tentukan dulu fungsi aksesori dan beban yang ditanggungnya. Pintu yang berat, misalnya, membutuhkan engsel dengan kapasitas yang sesuai.']),
             ('Perhatikan lokasi pemasangan', ['Area lembap seperti kamar mandi, dapur, atau luar ruangan membutuhkan material yang tahan karat.']),
             ('Cocokkan ukurannya', ['Ukur pintu, kusen, atau furnitur sebelum membeli agar aksesori terpasang pas tanpa perlu banyak penyesuaian.']),
             ('Jaga keseragaman tampilan', ['Gunakan finishing yang seragam di satu ruangan agar hasil renovasi terlihat rapi dan menyatu.']),
         ],
         faq=[('Apa yang perlu disiapkan sebelum meminta penawaran?', 'Siapkan daftar jenis aksesori, ukuran, jumlah, dan kota tujuan pengiriman.'),
              ('Apakah tersedia untuk kebutuhan proyek?', 'Sebutkan jumlah dan jadwal proyek Anda saat meminta penawaran agar tim kami dapat menyiapkan informasinya.')],
         recommend=['alpha-azura-avalon-aksesori-bangunan', 'maxton-peralatan-teknik', 'west-lake-mesin-bor-zwg-4']),
]
ARTICLE_CATS = [('tips-pengelasan', 'Tips pengelasan'), ('panduan-memilih-mesin', 'Panduan memilih mesin'),
                ('perawatan-alat-teknik', 'Perawatan alat teknik'), ('aksesori-bangunan', 'Aksesori bangunan')]


def post_card(a, i=0, listing=False):
    attrs = f' data-filter-item data-kategori="{a["cat"]}"' if listing else ''
    return f'''          <article class="post-card" data-reveal style="--i: {i % 3}"{attrs}>
            <figure class="post-card__media" data-slot="artikel-{a['slug']}" data-alt="Foto pendukung artikel">
              {pic(a['img'], a['alt'], '(min-width: 60rem) 45vw, 100vw', a['pos'])}
            </figure>
            <div class="post-card__body">
              <p class="post-meta"><a href="/artikel/?kategori={a['cat']}">{a['catlabel']}</a></p>
              <h3><a class="post-title-link" href="/artikel/{a['slug']}/">{a['title']}</a></h3>
              <span class="post-card__more" aria-hidden="true">Baca artikel {ARROW}</span>
            </div>
          </article>'''


# ---------------------------------------------------------------- page writer
def write_page(route, title, desc, current, body, hero_img, uses_map=False):
    # Photo credits were removed from the footer at the client's request (credits_line is kept for when they return).
    footer = FOOTER
    sets = IMG[hero_img][0]
    preload = ', '.join(f'/assets/img/{hero_img}-{s}.jpg {d}w' for s, d in sets)
    doc = f'''<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)} | PT Panatek Mulya Sejahtera</title>
  <meta name="description" content="{E(desc)}">
  <script>(function (d) {{ d.classList.add('js'); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {{ d.classList.add('motion'); setTimeout(function () {{ if (!window.ScrollTrigger) d.classList.remove('motion'); }}, 3000); }} }})(document.documentElement);</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&amp;display=swap">
  <link rel="preload" as="image" imagesrcset="{preload}" imagesizes="100vw" fetchpriority="high">
  <link rel="stylesheet" href="/css/site.css">
</head>
<body>
  <!-- Dibuat oleh tools/build-pages.py dari bagian bersama index.html. Ubah generator lalu jalankan ulang, jangan edit file ini langsung. -->
  {SPRITE}

  <a class="skip" href="#main">Langsung ke konten</a>

  {header_for(current)}

  <main id="main">
{body}  </main>

  {footer}

{WA_FLOAT}

{SLOT_SCRIPT}
  <script src="/assets/vendor/gsap/gsap.min.js" defer></script>
  <script src="/assets/vendor/gsap/ScrollTrigger.min.js" defer></script>
  <script src="/js/main.js" defer></script>
  <script src="/js/motion.js" defer></script>
</body>
</html>
'''
    out = ROOT / route.strip('/') / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding='utf-8')
    USED.clear()
    return out


# ---------------------------------------------------------------- pages
def page_tentang():
    hero = page_hero([('Beranda', '/'), ('Tentang Kami', None)], 'Dari toko Glodok ke jaringan nasional',
                     'PT Panatek Mulya Sejahtera memasok peralatan teknik dan aksesori bangunan sejak 1978.',
                     'divisi-teknik', 'Welder berhelm las otomatis mengelas di bawah rangka baja',
                     'Foto asli Panatek: toko, gudang, atau tim Panatek',
                     f'<a class="btn btn--accent" href="{quote_url()}">Minta Penawaran {WELL}</a><a class="btn btn--ghost-light" href="/produk/">Lihat Produk</a>', '50% 45%')
    profil = f'''    <!-- 1. Profil Perusahaan -->
    <section class="section" id="profil" aria-labelledby="profil-title">
      <div class="container intro" data-reveal>
        <figure class="intro__media" data-slot="profil" data-alt="Foto asli Panatek: kantor pusat atau gudang di Glodok">
          {pic('tentang', 'Deretan mata bor baja spiral, dilihat dari dekat', '(min-width: 60rem) 40vw, 100vw')}
        </figure>
        <div class="intro__body" data-placeholder="profil">
          <h2 id="profil-title">Supplier peralatan teknik dan aksesori bangunan</h2>
          <p class="lead">PT Panatek Mulya Sejahtera berkantor pusat di Glodok, Jakarta Barat. Kami memasok mesin las, mesin bor, perkakas, dan aksesori bangunan melalui jaringan dealer di seluruh Indonesia.</p>
          <dl class="intro__facts intro__facts--4">
            <div><dt>Berdiri sejak</dt><dd>1978</dd></div>
            <div><dt>Kantor pusat</dt><dd>Glodok, Jakarta Barat</dd></div>
            <div><dt>Jaringan dealer</dt><dd>160+ se-Indonesia</dd></div>
            <div><dt>Service center</dt><dd>6 kota</dd></div>
          </dl>
        </div>
      </div>
    </section>
'''
    sejarah = f'''    <!-- 2. Sejarah Perusahaan -->
    <section class="section band" id="sejarah" aria-labelledby="sejarah-title">
      <div class="container">
{head_center('Perjalanan sejak 1978', 'Dari satu toko di Glodok menjadi perusahaan dengan jaringan dealer nasional.', 'sejarah-title')}        <ol class="milestones" data-reveal style="--i: 1" data-rail>
          <li class="milestone">
            <span class="milestone__icon">{icon('map-pin', 'icon icon--lg')}</span>
            <span class="milestone__year">1978</span>
            <h3>Toko di Glodok</h3>
            <p>Usaha dimulai sebagai toko di kawasan Glodok, Jakarta Barat.</p>
          </li>
          <li class="milestone">
            <span class="milestone__icon">{icon('building', 'icon icon--lg')}</span>
            <span class="milestone__year">2003</span>
            <h3>PT Panatek didirikan</h3>
            <p>Usaha berkembang dan resmi berdiri sebagai PT Panatek Mulya Sejahtera.</p>
          </li>
          <li class="milestone milestone--now">
            <span class="milestone__icon">{icon('users', 'icon icon--lg')}</span>
            <span class="milestone__year">Kini</span>
            <h3>Jaringan nasional</h3>
            <p>160+ dealer se-Indonesia, service center di 6 kota, dan 12 armada pengiriman.</p>
          </li>
        </ol>
        <div class="rail-nav" aria-label="Geser perjalanan Panatek">
          <button type="button" class="rail-btn" data-rail-prev aria-label="Sebelumnya">{icon('chevron-left')}</button>
          <button type="button" class="rail-btn" data-rail-next aria-label="Berikutnya">{icon('chevron-right')}</button>
        </div>
      </div>
    </section>
'''
    misi = [
        'Memasok peralatan teknik dan aksesori bangunan dari brand pilihan melalui jaringan dealer di seluruh Indonesia.',
        'Memudahkan pembelian dengan penawaran yang jelas dan pengiriman yang tertata.',
        'Mendampingi pelanggan setelah pembelian melalui service center di enam kota.',
        'Mendukung tumbuhnya tenaga teknik terampil, termasuk melalui kegiatan pendidikan vokasi.',
    ]
    misi_items = ''.join(f'<li><span class="vm-list__num" aria-hidden="true">{i + 1:02d}</span><p>{m}</p></li>' for i, m in enumerate(misi))
    visi = f'''    <!-- 3. Visi & Misi (DRAF: disusun dari fakta sitemap, ganti dengan rumusan resmi Panatek) -->
    <section class="section" id="visi-misi" aria-labelledby="visi-title">
      <div class="container">
{head_center('Visi dan misi', 'Arah yang kami pegang sejak toko pertama di Glodok.', 'visi-title')}        <div class="vm-grid vm-grid--split" data-placeholder="visi-misi" data-reveal style="--i: 1">
          <article class="vm-card vm-card--visi">
            {icon('target', 'icon icon--lg vm-card__icon')}
            <h3>Visi</h3>
            <p class="vm-card__statement">Menjadi mitra pasokan peralatan teknik dan aksesori bangunan yang dipercaya bengkel, kontraktor, dan dealer di seluruh Indonesia.</p>
          </article>
          <article class="vm-card">
            {icon('flag', 'icon icon--lg vm-card__icon')}
            <h3>Misi</h3>
            <ol class="vm-list">{misi_items}</ol>
          </article>
        </div>
      </div>
    </section>
'''
    logos = ''.join(f'<li><a class="logo-cell" href="/produk/?brand={k}" aria-label="{n}, lihat produk"><img src="/assets/img/brands/{k}.png" width="{w}" height="{h}" alt="{n}" loading="lazy" decoding="async"></a></li>' for k, n, w, h in BRANDS_LOGO)
    brand = f'''    <!-- 4. Brand Principal & Brand Sendiri -->
    <section class="section band" id="brand" aria-labelledby="brand-title">
      <div class="container">
{head_center('Brand principal dan brand sendiri', 'Panatek memasok brand dari prinsipal sekaligus mengembangkan brand milik sendiri.', 'brand-title')}        <ul class="logo-row" data-reveal style="--i: 1">
          {logos}
        </ul>
        <div class="brand-types" data-placeholder="brand-principal" data-reveal style="--i: 2">
          <div class="brand-type">
            <h3>Brand principal</h3>
            <p>Brand dari prinsipal yang didistribusikan Panatek ke jaringan dealer.</p>
          </div>
          <div class="brand-type">
            <h3>Brand sendiri</h3>
            <p>Brand yang dikembangkan Panatek untuk kebutuhan pasar Indonesia.</p>
          </div>
        </div>
      </div>
    </section>
'''
    kontribusi = f'''    <!-- 5. Kontribusi & Sponsor -->
    <section class="section" id="kontribusi" aria-labelledby="kontribusi-title">
      <div class="container feature-split" data-reveal>
        <figure class="feature-split__media" data-slot="kontribusi" data-alt="Foto asli kegiatan LKS SMK yang disponsori Panatek">
          {pic('keunggulan-vokasi', 'Welder berhelm proyek dan sabuk pengaman bekerja di atas rangka baja', '(min-width: 60rem) 50vw, 100vw', '55% 40%')}
        </figure>
        <div class="feature-split__body">
          <p class="feature-split__figure">2011 sampai 2016</p>
          <h2 id="kontribusi-title">Mendukung pendidikan vokasi</h2>
          <p class="lead">Panatek menjadi sponsor Lomba Kompetensi Siswa (LKS) SMK pada 2011 sampai 2016, mendukung siswa kejuruan mengasah keterampilan teknik.</p>
        </div>
      </div>
    </section>
'''
    jangkauan = f'''    <!-- 6. Jangkauan Layanan -->
    <section class="section-panel" id="jangkauan" aria-labelledby="jangkauan-title">
      <div class="panel panel--dark reach">
        <div class="container">
{head_center('Jangkauan layanan Panatek', 'Pembelian lewat dealer, servis di enam kota, dan pengiriman armada sendiri.', 'jangkauan-title')}          <dl class="figures" data-reveal style="--i: 1">
            <div><dt>Dealer se-Indonesia</dt><dd>160+</dd></div>
            <div><dt>Kota service center</dt><dd>6</dd></div>
            <div><dt>Armada pengiriman</dt><dd>12</dd></div>
            <div><dt>Pengiriman langsung</dt><dd>Jabodetabek</dd></div>
          </dl>
          <div class="reach__actions" data-reveal style="--i: 2">
            <a class="btn btn--light" href="/dealer-service-center/">Lihat Dealer &amp; Service Center {WELL}</a>
          </div>
        </div>
      </div>
    </section>
'''
    galeri = f'''    <!-- 7. Galeri & Kegiatan (foto asli menyusul) -->
    <section class="section" id="galeri" aria-labelledby="galeri-title">
      <div class="container">
{split_head('Galeri dan kegiatan', 'Toko Glodok, armada pengiriman, dan distribution center Panatek.', 'galeri-title')}        <div class="gallery" data-placeholder="galeri" data-rail>
          <figure class="gallery__item gallery__item--tall" data-reveal style="--i: 0">
            <div class="gallery__media" data-slot="galeri-toko" data-alt="Foto asli toko Panatek di Glodok">{pic('glodok', 'Gerbang kawasan Glodok, Jakarta Barat', '(min-width: 40rem) 33vw, 100vw', '50% 40%')}</div>
            <figcaption>Kawasan Glodok, tempat toko pertama berdiri pada 1978</figcaption>
          </figure>
          <figure class="gallery__item" data-reveal style="--i: 1">
            <div class="gallery__media" data-slot="galeri-armada" data-alt="Foto asli armada pengiriman Panatek">{pic('armada', 'Truk pengiriman barang berwarna kuning', '(min-width: 40rem) 33vw, 100vw', '50% 60%')}</div>
            <figcaption>Armada pengiriman</figcaption>
          </figure>
          <figure class="gallery__item" data-reveal style="--i: 2">
            <div class="gallery__media" data-slot="galeri-gudang" data-alt="Foto asli distribution center Panatek">{pic('gudang', 'Gudang dengan rak palet bertingkat dan forklift', '(min-width: 40rem) 33vw, 100vw', '50% 50%')}</div>
            <figcaption>Distribution center</figcaption>
          </figure>
        </div>
        <div class="rail-nav" aria-label="Geser galeri">
          <button type="button" class="rail-btn" data-rail-prev aria-label="Sebelumnya">{icon('chevron-left')}</button>
          <button type="button" class="rail-btn" data-rail-next aria-label="Berikutnya">{icon('chevron-right')}</button>
        </div>
      </div>
    </section>
'''
    body = hero + profil + sejarah + visi + brand + kontribusi + jangkauan + galeri + cta()
    return write_page('tentang-kami', 'Tentang Kami', 'Profil PT Panatek Mulya Sejahtera: berawal dari toko di Glodok pada 1978, kini memasok peralatan teknik dan aksesori bangunan melalui 160+ dealer se-Indonesia.', 'tentang', body, 'divisi-teknik')


def page_produk():
    hero = page_hero([('Beranda', '/'), ('Produk', None)], 'Katalog peralatan teknik Panatek',
                     'Telusuri mesin las, mesin bor, perkakas, dan aksesori bangunan per kategori.',
                     'artikel-las', 'Welder berhelm mengelas sambungan pipa baja dengan las MIG',
                     'Foto asli Panatek: deretan produk di gudang atau toko', f'<a class="btn btn--accent" href="{quote_url()}">Minta Penawaran {WELL}</a>', '50% 45%')
    chips = '<button type="button" class="chip" data-filter="kategori" data-value="" aria-pressed="true">Semua</button>' + ''.join(
        f'<button type="button" class="chip" data-filter="kategori" data-value="{k}" aria-pressed="false">{v}</button>' for k, v in CATEGORIES)
    cards = '\n'.join(product_card(p, i, listing=True) for i, p in enumerate(PRODUCTS))
    daftar = f'''    <!-- 1. Intro Produk & Filter Kategori + 2. Daftar Produk -->
    <section class="section" id="daftar-produk" aria-labelledby="daftar-title" data-filter-scope>
      <div class="container">
{split_head('Pilih kategori produk', 'Setiap produk punya halaman detail berisi deskripsi, spesifikasi, dan tombol permintaan penawaran.', 'daftar-title')}        <div class="filter-bar" data-reveal>
          <div class="chips" role="group" aria-label="Filter kategori produk">{chips}</div>
          <p class="filter-status" role="status" data-filter-status>Menampilkan 6 produk</p>
        </div>
        <ul class="product-grid" data-filter-list>
{cards}
        </ul>
        <div class="empty-state" data-filter-empty hidden>
          {icon('package', 'icon icon--lg')}
          <h3>Produk belum tersedia di filter ini</h3>
          <p data-empty-text>Coba kategori lain, atau tanyakan langsung kebutuhan Anda kepada tim kami.</p>
          <div class="empty-state__actions">
            <button type="button" class="btn btn--outline" data-filter-reset>Tampilkan semua produk</button>
            <a class="link-arrow" href="/kontak" data-wa>Tanya via WhatsApp {ARROW}</a>
          </div>
        </div>
      </div>
    </section>
'''
    logos = ''.join(f'<li><button type="button" class="logo-cell" data-filter="brand" data-value="{k}" aria-pressed="false" aria-label="Tampilkan produk {n}"><img src="/assets/img/brands/{k}.png" width="{w}" height="{h}" alt="" loading="lazy" decoding="async"></button></li>' for k, n, w, h in BRANDS_LOGO)
    perbrand = f'''    <!-- 3. Telusuri per Brand -->
    <section class="section band" id="brand" aria-labelledby="brand-title">
      <div class="container">
{head_center('Telusuri per brand', 'Pilih brand untuk menyaring daftar produk di atas.', 'brand-title')}        <ul class="logo-row" data-reveal style="--i: 1">{logos}</ul>
      </div>
    </section>
'''
    panduan = f'''    <!-- 4. Panduan Memilih Produk -->
    <section class="section" id="panduan" aria-labelledby="panduan-title">
      <div class="container">
{split_head('Panduan memilih produk', 'Pertimbangan singkat sebelum Anda meminta penawaran.', 'panduan-title')}        <ol class="guide" data-reveal style="--i: 1">
          <li class="guide__row">
            <h3>Mesin las inverter atau trafo?</h3>
            <div>
              <p>Mesin las inverter lebih ringan dan mudah dipindah. Mesin las trafo cocok dipakai menetap di bengkel. Pastikan daya listrik di lokasi Anda mencukupi.</p>
              <a class="link-arrow" href="/artikel/memilih-mesin-las-inverter-atau-trafo/">Baca panduannya {ARROW}</a>
            </div>
          </li>
          <li class="guide__row">
            <h3>Kapasitas mesin bor</h3>
            <div>
              <p>Sesuaikan kapasitas bor dengan diameter lubang dan jenis material yang paling sering Anda kerjakan.</p>
              <a class="link-arrow" href="/artikel/merawat-mesin-bor-agar-presisi/">Tips merawat mesin bor {ARROW}</a>
            </div>
          </li>
          <li class="guide__row">
            <h3>Aksesori dan perkakas</h3>
            <div>
              <p>Pilih material dan ukuran sesuai lokasi pemasangan, terutama untuk area lembap atau luar ruangan.</p>
              <a class="link-arrow" href="/artikel/memilih-aksesori-bangunan-renovasi/">Panduan aksesori bangunan {ARROW}</a>
            </div>
          </li>
        </ol>
      </div>
    </section>
'''
    faq_html = faq([
        ('Bagaimana cara membeli produk Panatek?', 'Beli melalui dealer Panatek terdekat, atau kirim permintaan penawaran lewat halaman Kontak dan WhatsApp.'),
        ('Mengapa harga tidak dicantumkan di website?', 'Harga menyesuaikan produk, jumlah, dan kota tujuan. Kirim permintaan penawaran agar tim kami dapat memberikan harga yang sesuai.'),
        ('Bisakah membeli dalam jumlah besar?', 'Sebutkan jumlah yang Anda butuhkan saat meminta penawaran agar informasinya dapat disiapkan.'),
        ('Apakah produk bergaransi?', 'Ketentuan garansi berbeda untuk tiap produk. Informasinya ada di halaman Dealer &amp; Service Center.'),
        ('Apakah pembelian bisa dikirim?', 'Armada Panatek melayani pengiriman di Jabodetabek. Untuk kota lain, sebutkan kota tujuan saat meminta penawaran.'),
    ], 'faq-pembelian', title='Pertanyaan seputar pembelian', band=True)
    body = hero + daftar + perbrand + panduan + faq_html + cta('Butuh harga untuk produk tertentu?', 'Kirim permintaan penawaran, tim kami menyiapkan harganya.')
    return write_page('produk', 'Produk', 'Katalog produk Panatek: mesin las inverter dan trafo, mesin bor, peralatan teknik, aksesori bangunan, dan pembersih bertekanan.', 'produk', body, 'artikel-las')


def page_product(p):
    trail = [('Beranda', '/'), ('Produk', '/produk/'), (p['name'], None)]
    logo = (f'<img class="product-hero__logo" src="/assets/img/brands/{p["logo"][0]}.png" width="{p["logo"][1]}" height="{p["logo"][2]}" alt="{p["brand"]}">'
            if p['logo'] else f'<p class="product-hero__brand">{p["brand"]}</p>')
    model = p['known'].get('Model')
    facts = f'<div><dt>Brand</dt><dd>{p["brand"]}</dd></div><div><dt>Kategori</dt><dd>{p["cat"]}</dd></div>'
    if model:
        facts += f'<div><dt>Model</dt><dd>{model}</dd></div>'
    USED.append(p['img'])
    sets, w, h = IMG[p['img']]
    srcset = ', '.join(f'/assets/img/{p["img"]}-{s}.jpg {d}w' for s, d in sets)
    hero = f'''    <!-- 1. Banner & CTA -->
    <section class="product-hero" aria-labelledby="page-title" data-hero>
      <div class="container product-hero__grid">
        <div class="product-hero__body">
          {breadcrumb(trail)}
          {logo}
          <h1 id="page-title">{p['h1']}</h1>
          <p class="lead">{p['lead']}</p>
          <dl class="product-hero__facts">{facts}</dl>
          <div class="product-hero__actions">
            <a class="btn btn--accent" href="{quote_url(p['value'])}">Minta Penawaran {WELL}</a>
            <a class="btn btn--ghost-light" href="{quote_url(p['value'])}" data-produk="{p['value']}">{WA}Tanya via WhatsApp</a>
          </div>
        </div>
        <figure class="product-hero__media" data-slot="produk-utama" data-alt="Foto studio {E(p['name'].lower())} {E(p['brand'])} dari depan, latar bersih">
          <img src="/assets/img/{p['img']}-{sets[1][0]}.jpg" srcset="{srcset}" sizes="(min-width: 60rem) 45vw, 100vw" width="{w}" height="{h}" alt="" fetchpriority="high" decoding="async" style="object-position: {p['pos']}">
        </figure>
      </div>
    </section>
'''
    fungsi = ''.join(f'<li>{icon("check")}<span>{f}</span></li>' for f in p['fungsi'])
    deskripsi = f'''    <!-- 2. Deskripsi Produk -->
    <section class="section" id="deskripsi" aria-labelledby="deskripsi-title">
      <div class="container two-col" data-placeholder="deskripsi-produk">
        <div data-reveal>
          <h2 id="deskripsi-title">Deskripsi produk</h2>
          <p class="two-col__text">{p['desc'][0]}</p>
          <p class="two-col__note">{p['desc'][1]}</p>
        </div>
        <div class="two-col__aside" data-reveal style="--i: 1">
          <h3>Fungsi dan kegunaan</h3>
          <ul class="check-list">{fungsi}</ul>
        </div>
      </div>
    </section>
'''
    rows = f'<tr><th scope="row">Brand</th><td>{p["brand"]}</td></tr><tr><th scope="row">Kategori</th><td>{p["cat"]}</td></tr>'
    pending = '<span class="spec-pending">Menunggu data resmi</span>'
    for s in p['specs']:
        v = p['known'].get(s) or pending
        rows += f'<tr><th scope="row">{s}</th><td>{v}</td></tr>'
    spes = f'''    <!-- 3. Spesifikasi Teknis -->
    <section class="section band" id="spesifikasi" aria-labelledby="spesifikasi-title">
      <div class="container spec-layout">
        <div class="spec-layout__head" data-reveal>
          <h2 id="spesifikasi-title">Spesifikasi teknis</h2>
          <p class="lead">Spesifikasi resmi sedang disiapkan.</p>
          <a class="btn btn--outline" href="{quote_url(p['value'])}">Minta Spesifikasi {icon('arrow-up-right', 'icon btn__arrow')}</a>
        </div>
        <div class="spec-table-wrap" data-placeholder="spesifikasi" data-reveal style="--i: 1">
          <table class="spec-table">
            <caption class="visually-hidden">Spesifikasi teknis {p['h1']}</caption>
            <tbody>{rows}</tbody>
          </table>
        </div>
      </div>
    </section>
'''
    aplikasi = ''.join(f'<li>{icon("check")}<span>{a}</span></li>' for a in p['aplikasi'])
    keunggulan = f'''    <!-- 4. Keunggulan & Aplikasi -->
    <section class="section" id="keunggulan" aria-labelledby="keunggulan-title">
      <div class="container">
{head_center('Keunggulan dan aplikasi', '', 'keunggulan-title')}        <div class="ka-grid" data-reveal style="--i: 1">
          <article class="ka-card" data-placeholder="keunggulan-produk">
            {icon('shield', 'icon icon--lg ka-card__icon')}
            <h3>Keunggulan produk</h3>
            <p>{fill('Keunggulan produk akan diisi dari data resmi Panatek.')}</p>
          </article>
          <article class="ka-card">
            {icon('wrench', 'icon icon--lg ka-card__icon')}
            <h3>Aplikasi dan penggunaan</h3>
            <ul class="check-list">{aplikasi}</ul>
          </article>
        </div>
      </div>
    </section>
'''
    if p['models']:
        mcards = ''.join(f'''<li class="model-card"><h3>{m}</h3><p>{d}</p><a class="link-arrow" href="{quote_url(p['value'] + ' (' + m + ')')}">Tanya harga {ARROW}</a></li>''' for m, d in p['models'])
        mbody = f'<ul class="model-grid model-grid--{len(p["models"])}" data-reveal style="--i: 1">{mcards}</ul>'
    else:
        mbody = f'<div class="model-empty" data-placeholder="model-varian" data-reveal style="--i: 1"><p>{fill("Daftar model dan varian menunggu data resmi.")}</p><a class="link-arrow" href="{quote_url(p["value"])}">Tanyakan model yang tersedia {ARROW}</a></div>'
    model_html = f'''    <!-- 5. Daftar Model / Varian -->
    <section class="section band" id="model" aria-labelledby="model-title">
      <div class="container">
{split_head('Model dan varian', 'Pilih model yang sesuai, lalu minta harga untuk model tersebut.', 'model-title')}        {mbody}
      </div>
    </section>
'''
    related = '\n'.join(product_card(P[s], i) for i, s in enumerate(p['related']))
    terkait = f'''    <!-- 6. Produk Terkait -->
    <section class="section" id="terkait" aria-labelledby="terkait-title">
      <div class="container">
{split_head('Produk terkait', '', 'terkait-title', f'<a class="link-arrow" href="/produk/">Semua produk {ARROW}</a>')}        <ul class="product-grid">
{related}
        </ul>
      </div>
    </section>
'''
    cities = ''.join(f'<li>{c}</li>' for c, _, _ in CITIES)
    dealer = f'''    <!-- 7. Dealer Terdekat -->
    <section class="section-panel" id="dealer" aria-labelledby="dealer-title">
      <div class="panel dealer-band">
        <div class="container dealer-band__grid" data-reveal>
          <div>
            <p class="dealer-band__num">160+</p>
            <p class="dealer-band__label">dealer se-Indonesia</p>
          </div>
          <div class="dealer-band__body">
            <h2 id="dealer-title">Beli di dealer terdekat</h2>
            <p>Cari dealer Panatek di kota Anda. Garansi dan perbaikan dilayani di service center:</p>
            <ul class="city-list">{cities}</ul>
            <a class="btn btn--brand" href="/dealer-service-center/">Cari Dealer Terdekat {WELL}</a>
          </div>
        </div>
      </div>
    </section>
'''
    body = hero + deskripsi + spes + keunggulan + model_html + terkait + dealer + cta(f'Minta penawaran {p["name"].lower()} {p["brand"]}', 'Sebutkan jumlah dan kota tujuan, tim kami menyiapkan harganya.', p['value'])
    return write_page(f'produk/{p["slug"]}', p['h1'].replace('&amp;', '&'), f'{p["h1"].replace("&amp;", "dan")}: {p["lead"]} Minta penawaran harga dari PT Panatek Mulya Sejahtera.', 'produk', body, p['img'])


def page_dealer():
    hero = page_hero([('Beranda', '/'), ('Dealer &amp; Service Center', None)], 'Dealer dan service center Panatek',
                     '160+ dealer se-Indonesia, plus service center di enam kota.',
                     'slide-bangunan', 'Rangka baja gedung bertingkat yang sedang dibangun, dengan derek menara di puncaknya',
                     'Foto asli Panatek: dealer atau service center',
                     f'<a class="btn btn--accent" href="#peta">Lihat Peta {WELL}</a><a class="btn btn--ghost-light" href="#jadi-dealer">Jadi Dealer Panatek</a>', '62% 50%')
    peta = f'''    <!-- 1. Peta Dealer -->
    <section class="section" id="peta" aria-labelledby="peta-title">
      <div class="container">
{split_head('Peta jaringan Panatek', 'Penanda menunjukkan kota service center. Data lokasi 160+ dealer sedang disiapkan.', 'peta-title')}        <div class="dealer__well" data-reveal style="--i: 1">
          <div class="dealer__side">
            <div class="dealer__figure">
              <p class="dealer__num">160+</p>
              <p class="dealer__num-label">dealer se-Indonesia</p>
            </div>
            <div class="dealer__body">
              <p>Sebutkan kota Anda, tim kami tunjukkan dealer terdekat.</p>
              <ul class="dealer-list" data-placeholder="data-dummy">{''.join(f'<li><span>{n}</span><span>{c}</span></li>' for n, c in DUMMY['dealers'])}</ul>
              <div class="dealer__actions">
                <a class="btn btn--brand" href="/kontak" data-wa>Tanya Dealer Terdekat {WELL}</a>
              </div>
            </div>
          </div>
          <figure class="sc-map">
            <div class="sc-map__canvas" id="sc-map" role="region" aria-label="Peta kota service center Panatek: Pekanbaru, Jakarta, Bandung, Surabaya, Bali, dan Makassar" data-map>
              <p class="sc-map__fallback">Peta tidak dapat dimuat. Service center ada di Pekanbaru, Jakarta, Bandung, Surabaya, Bali, dan Makassar.</p>
            </div>
            <figcaption>Penanda menunjukkan kota, bukan alamat.</figcaption>
          </figure>
        </div>
      </div>
    </section>
'''
    cards = ''.join(f'''
          <li class="sc-card">
            {icon('map-pin', 'icon icon--lg sc-card__icon')}
            <h3>{c}</h3>
            <p class="sc-card__meta">{prov}, {zone}</p>
            <dl class="sc-card__info" data-placeholder="data-dummy">
              <div>{icon('map-pin', 'icon icon--sm')}<dt class="visually-hidden">Alamat</dt><dd>{DUMMY['service'][c][0]}</dd></div>
              <div>{icon('phone', 'icon icon--sm')}<dt class="visually-hidden">Telepon</dt><dd>{DUMMY['service'][c][1]}</dd></div>
              <div>{icon('clock', 'icon icon--sm')}<dt class="visually-hidden">Jam layanan</dt><dd>{DUMMY['sc_jam']}</dd></div>
            </dl>
            <a class="link-arrow" href="/kontak" data-wa>Hubungi service center {ARROW}</a>
          </li>''' for c, prov, zone in CITIES)
    sc = f'''    <!-- 2. Service Center -->
    <section class="section band" id="service-center" aria-labelledby="sc-title">
      <div class="container">
{head_center('Service center di enam kota', 'Garansi dan perbaikan produk Panatek dilayani di kota berikut.', 'sc-title')}        <ul class="sc-grid" data-placeholder="alamat-service-center" data-reveal style="--i: 1">{cards}
        </ul>
      </div>
    </section>
'''
    areas = ''.join(f'<li>{a}</li>' for a in ['Jakarta', 'Bogor', 'Depok', 'Tangerang', 'Bekasi'])
    kirim = f'''    <!-- 3. Pengiriman Jabodetabek -->
    <section class="section" id="pengiriman" aria-labelledby="kirim-title">
      <div class="container feature-split feature-split--reverse" data-reveal>
        <figure class="feature-split__media" data-slot="armada" data-alt="Foto asli armada pengiriman Panatek">
          {pic('armada', 'Truk pengiriman barang berwarna kuning', '(min-width: 60rem) 50vw, 100vw', '50% 60%')}
        </figure>
        <div class="feature-split__body">
          <p class="feature-split__figure">12 armada</p>
          <h2 id="kirim-title">Pengiriman Jabodetabek</h2>
          <p class="lead">Armada Panatek melayani pengiriman langsung ke wilayah Jabodetabek.</p>
          <ul class="city-list">{areas}</ul>
          <p class="feature-split__note">Untuk kota di luar Jabodetabek, sebutkan kota tujuan saat meminta penawaran.</p>
        </div>
      </div>
    </section>
'''
    garansi = f'''    <!-- 4. Garansi & Layanan Purna Jual -->
    <section class="section band" id="garansi" aria-labelledby="garansi-title">
      <div class="container">
{head_center('Garansi dan layanan purna jual', '', 'garansi-title')}        <div class="ka-grid" data-reveal style="--i: 1">
          <article class="ka-card" data-placeholder="garansi">
            {icon('shield', 'icon icon--lg ka-card__icon')}
            <h3>Garansi produk</h3>
            <p>Ketentuan garansi berbeda untuk tiap produk.</p>
            <dl class="terms" data-placeholder="data-dummy">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in DUMMY['garansi'])}</dl>
          </article>
          <article class="ka-card">
            {icon('wrench', 'icon icon--lg ka-card__icon')}
            <h3>Layanan purna jual</h3>
            <p>Perbaikan dan perawatan produk Panatek dilayani di service center Pekanbaru, Jakarta, Bandung, Surabaya, Bali, dan Makassar.</p>
            <a class="link-arrow" href="#service-center">Lihat service center {ARROW}</a>
          </article>
        </div>
      </div>
    </section>
'''
    jadi = f'''    <!-- 5. Jadi Dealer Panatek -->
    <section class="section-panel" id="jadi-dealer" aria-labelledby="jadi-title">
      <div class="panel panel--dark partner">
        <figure class="partner__media" data-slot="dealer-mitra" data-alt="Foto asli gudang atau dealer mitra Panatek">
          {pic('gudang', '', '(min-width: 60rem) 50vw, 100vw', '50% 50%')}
        </figure>
        <div class="partner__body" data-reveal>
          {icon('users', 'icon icon--lg partner__icon')}
          <h2 id="jadi-title">Bergabung sebagai dealer Panatek</h2>
          <p class="lead">Panatek terbuka untuk mitra dealer baru di berbagai kota. Hubungi tim kami untuk membicarakan kerja sama.</p>
          <div class="partner__actions">
            <a class="btn btn--accent" href="/kontak">Hubungi Tim Kemitraan {WELL}</a>
            <a class="btn btn--ghost-light" href="/kontak" data-wa>{WA}Chat WhatsApp</a>
          </div>
        </div>
      </div>
    </section>
'''
    body = hero + peta + sc + kirim + garansi + jadi + cta()
    return write_page('dealer-service-center', 'Dealer & Service Center', 'Jaringan 160+ dealer Panatek se-Indonesia, service center di Pekanbaru, Jakarta, Bandung, Surabaya, Bali, dan Makassar, serta pengiriman Jabodetabek.', 'dealer', body, 'slide-bangunan', uses_map=True)


def page_artikel():
    hero = page_hero([('Beranda', '/'), ('Artikel', None)], 'Panduan las dan perawatan alat',
                     'Tips pengelasan, panduan memilih mesin, dan perawatan alat teknik.',
                     'artikel-elektroda', 'Welder berhelm las otomatis mengelas dengan elektroda di luar ruangan',
                     'Foto asli Panatek: proses las di bengkel', '', '50% 40%')
    chips = '<button type="button" class="chip" data-filter="kategori" data-value="" aria-pressed="true">Semua</button>' + ''.join(
        f'<button type="button" class="chip" data-filter="kategori" data-value="{k}" aria-pressed="false">{v}</button>' for k, v in ARTICLE_CATS)
    cards = '\n'.join(post_card(a, i, listing=True) for i, a in enumerate(ARTICLES))
    body = hero + f'''    <!-- 1. Kategori Artikel + 2. Daftar Artikel -->
    <!-- PLACEHOLDER: artikel adalah contoh; ganti dengan artikel terbit -->
    <section class="section" id="daftar-artikel" aria-labelledby="artikel-title" data-filter-scope>
      <div class="container">
{split_head('Artikel terbaru', 'Pilih kategori untuk menyaring artikel.', 'artikel-title')}        <div class="filter-bar" data-reveal>
          <div class="chips" role="group" aria-label="Filter kategori artikel">{chips}</div>
          <p class="filter-status" role="status" data-filter-status data-noun="artikel">Menampilkan {len(ARTICLES)} artikel</p>
        </div>
        <div class="post-grid" data-filter-list data-placeholder="artikel">
{cards}
        </div>
        <div class="empty-state" data-filter-empty hidden>
          {icon('package', 'icon icon--lg')}
          <h3>Belum ada artikel di kategori ini</h3>
          <p data-empty-text>Artikel baru akan segera ditambahkan.</p>
          <div class="empty-state__actions"><button type="button" class="btn btn--outline" data-filter-reset>Tampilkan semua artikel</button></div>
        </div>
      </div>
    </section>
'''
    return write_page('artikel', 'Artikel', 'Artikel Panatek: tips pengelasan, panduan memilih mesin las, perawatan alat teknik, dan aksesori bangunan.', 'artikel', body, 'artikel-elektroda')


def page_article(a):
    hero = page_hero([('Beranda', '/'), ('Artikel', '/artikel/'), (a['catlabel'], None)], a['title'], '',
                     a['img'], a['alt'], 'Foto pendukung artikel', '', a['pos'], 'page-hero--article')
    hero = hero.replace('\n        <p class="lead page-hero__lead"></p>',
                        f'\n        <p class="page-hero__meta"><a href="/artikel/?kategori={a["cat"]}">{a["catlabel"]}</a></p>')
    toc = ''.join(f'<li><a href="#bagian-{i + 1}">{t}</a></li>' for i, (t, _) in enumerate(a['sections']))
    toc += '<li><a href="#rekomendasi">Rekomendasi produk</a></li><li><a href="#faq-artikel">FAQ</a></li>'
    sections = ''.join(f'''
          <section class="prose__section" id="bagian-{i + 1}" aria-labelledby="bagian-{i + 1}-title">
            <h2 id="bagian-{i + 1}-title">{t}</h2>
            {''.join(f'<p>{x}</p>' for x in ps)}
          </section>''' for i, (t, ps) in enumerate(a['sections']))
    recs = '\n'.join(product_card(P[s], i) for i, s in enumerate(a['recommend']))
    faqs = ''.join(f'''
            <details class="faq-item">
              <summary>{q}<span class="faq-item__icon" aria-hidden="true"><svg class="icon"><use href="#i-plus"/></svg></span></summary>
              <div class="faq-item__body"><p>{ans}</p></div>
            </details>''' for q, ans in a['faq'])
    body = hero + f'''    <!-- PLACEHOLDER: isi artikel adalah contoh panduan umum; tinjau dan ganti dengan artikel resmi -->
    <section class="section article" aria-label="Isi artikel">
      <div class="container article__grid" data-placeholder="isi-artikel">
        <!-- 2. Daftar Isi -->
        <nav class="toc" aria-labelledby="toc-title">
          <details class="toc__box" open data-toc>
            <summary id="toc-title">Daftar isi</summary>
            <ol>{toc}</ol>
          </details>
        </nav>
        <article class="prose">
          <!-- 1. Jawaban / ringkasan singkat -->
          <section class="article-summary" aria-labelledby="ringkasan-title">
            <h2 id="ringkasan-title">Jawaban singkat</h2>
            <p>{a['summary']}</p>
          </section>
          <!-- 3. Konten Artikel -->{sections}
        </article>
      </div>
    </section>
    <!-- 4. Rekomendasi Produk -->
    <section class="section band" id="rekomendasi" aria-labelledby="rekomendasi-title">
      <div class="container">
{split_head('Produk yang relevan', 'Produk Panatek yang berkaitan dengan topik artikel ini.', 'rekomendasi-title', f'<a class="link-arrow" href="/produk/">Semua produk {ARROW}</a>')}        <ul class="product-grid">
{recs}
        </ul>
      </div>
    </section>
    <!-- 5. FAQ & Penulis -->
    <section class="section" id="faq-artikel" aria-labelledby="faq-artikel-title">
      <div class="container faq__grid">
        <div class="faq__head" data-reveal>
          <h2 id="faq-artikel-title">Pertanyaan terkait</h2>
          <div class="author" data-placeholder="penulis">
            <span class="author__avatar" aria-hidden="true">P</span>
            <div>
              <p class="author__name">Tim Panatek</p>
              <p class="author__role">{fill('Nama dan jabatan penulis menyusul.')}</p>
            </div>
          </div>
        </div>
        <div class="faq__list" data-reveal style="--i: 1">{faqs}
        </div>
      </div>
    </section>
'''
    return write_page(f'artikel/{a["slug"]}', a['title'], a['summary'], 'artikel', body, a['img'])


def page_kontak():
    gmaps = 'https://www.google.com/maps/search/?api=1&amp;query=' + urllib.parse.quote_plus('Glodok, Jakarta Barat')
    hero = page_hero([('Beranda', '/'), ('Kontak', None)], 'Hubungi Panatek',
                     'Kirim kebutuhan Anda lewat formulir atau WhatsApp.',
                     'slide-las', 'Welder berhelm las dan rompi reflektif mengelas sambungan pipa baja di lapangan',
                     'Foto asli kantor pusat Panatek di Glodok',
                     f'<a class="btn btn--accent" href="#form-penawaran">Isi Formulir Penawaran {WELL}</a><a class="btn btn--ghost-light" href="#form-penawaran" data-wa>{WA}Chat WhatsApp</a>', '70% 55%')
    info = f'''    <!-- 1. Kantor Pusat, 2. Jam Operasional, 3. Kontak, 4. WhatsApp -->
    <section class="section" id="info-kontak" aria-labelledby="info-title">
      <div class="container">
        <h2 class="visually-hidden" id="info-title">Informasi kontak</h2>
        <ul class="info-grid" data-reveal>
          <li class="info-card">
            {icon('map-pin', 'icon icon--lg info-card__icon')}
            <h3>Kantor pusat</h3>
            <p class="info-card__main">Glodok, Jakarta Barat</p>
            <p data-placeholder="data-dummy">{DUMMY['alamat']}</p>
          </li>
          <li class="info-card">
            {icon('clock', 'icon icon--lg info-card__icon')}
            <h3>Jam operasional</h3>
            <p class="info-card__main">Senin sampai Sabtu</p>
            <p data-placeholder="data-dummy">{DUMMY['jam'][0]}<br>{DUMMY['jam'][1]}</p>
          </li>
          <li class="info-card">
            {icon('phone', 'icon icon--lg info-card__icon')}
            <h3>Telepon &amp; email</h3>
            <p class="info-card__main" data-placeholder="data-dummy">{DUMMY['telepon']}</p>
            <p data-placeholder="data-dummy">{DUMMY['email']}</p>
          </li>
          <li class="info-card info-card--accent">
            {icon('whatsapp', 'icon icon--lg icon--fill info-card__icon')}
            <h3>WhatsApp</h3>
            <p class="info-card__main" data-placeholder="data-dummy">{DUMMY['whatsapp']}</p>
            <p>Cara tercepat untuk bertanya produk dan harga.</p>
            <a class="btn btn--brand btn--sm" href="#form-penawaran" data-wa>Chat WhatsApp {WELL}</a>
          </li>
        </ul>
      </div>
    </section>
'''
    lokasi = f'''    <!-- 5. Lokasi Kantor -->
    <section class="section band" id="lokasi" aria-labelledby="lokasi-title">
      <div class="container location">
        <div class="location__body" data-reveal>
          <h2 id="lokasi-title">Lokasi kantor pusat</h2>
          <p class="lead">Kantor pusat Panatek berada di kawasan Glodok, Jakarta Barat, lokasi toko pertama sejak 1978.</p>
          <a class="btn btn--brand" href="{gmaps}" target="_blank" rel="noopener">Lihat di Maps {icon('external', 'icon btn__arrow')}</a>
          <p class="location__note">Penanda menunjukkan kawasan Glodok, bukan titik alamat.</p>
        </div>
        <div class="location__map" data-reveal style="--i: 1">
          <div class="sc-map__canvas" role="region" aria-label="Peta kawasan Glodok, Jakarta Barat" data-map data-map-points='[{{"city":"Glodok, Jakarta Barat","lat":-6.1446,"lng":106.8150}}]' data-map-zoom="15">
            <p class="sc-map__fallback">Peta tidak dapat dimuat. Kantor pusat berada di Glodok, Jakarta Barat.</p>
          </div>
        </div>
      </div>
    </section>
'''
    opts = ''.join(f'<option>{p["value"]}</option>' for p in PRODUCTS) + '<option>Lainnya</option>'
    form_social_items = ''.join(
        f'<li>{icon(ic, "icon icon--lg")}<span class="form-social__text"><span class="form-social__name">{name}</span><span class="form-social__handle">{handle}</span></span></li>'
        for ic, name, handle in DUMMY['sosmed'])
    form = f'''    <!-- 6. Form Minta Penawaran -->
    <section class="section-panel" id="form-penawaran" aria-labelledby="form-title">
      <div class="panel panel--dark form-panel">
        <div class="container form-panel__grid">
          <div class="form-panel__intro" data-reveal>
            <h2 id="form-title">Formulir minta penawaran</h2>
            <p class="lead">Isi formulir berikut. Formulir ini membuka WhatsApp dengan pesan yang sudah terisi.</p>
            <div class="form-social" data-placeholder="data-dummy">
              <h3 class="form-social__title">Ikuti Panatek di media sosial</h3>
              <ul class="form-social__list">{form_social_items}</ul>
            </div>
          </div>
          <form class="quote-form" id="quote-form" data-endpoint="" novalidate data-reveal style="--i: 1">
            <div class="field">
              <label for="f-nama">Nama</label>
              <input id="f-nama" name="nama" type="text" autocomplete="name" required>
            </div>
            <div class="field">
              <label for="f-perusahaan">Perusahaan <span class="field__opt">(opsional)</span></label>
              <input id="f-perusahaan" name="perusahaan" type="text" autocomplete="organization">
            </div>
            <div class="field field--full">
              <label for="f-produk">Produk diminati</label>
              <select id="f-produk" name="produk" required>
                <option value="">Pilih produk</option>{opts}
              </select>
            </div>
            <div class="field">
              <label for="f-jumlah">Jumlah</label>
              <input id="f-jumlah" name="jumlah" type="text" inputmode="numeric" autocomplete="off" placeholder="mis. 5 unit" required>
            </div>
            <div class="field">
              <label for="f-kota">Kota tujuan</label>
              <input id="f-kota" name="kota" type="text" autocomplete="address-level2" required>
            </div>
            <div class="field field--full">
              <label for="f-catatan">Catatan <span class="field__opt">(opsional)</span></label>
              <textarea id="f-catatan" name="catatan" rows="3" placeholder="Model, ukuran, atau kebutuhan lain"></textarea>
            </div>
            <div class="quote-form__foot">
              <button class="btn btn--accent" type="submit">Kirim Permintaan {WELL}</button>
              <p class="quote-form__status" id="form-status" role="status" aria-live="polite"></p>
            </div>
          </form>
        </div>
      </div>
    </section>
'''
    faq_html = faq([
        ('Apa saja yang perlu disebutkan saat meminta penawaran?', 'Sebutkan produk, jumlah, dan kota tujuan. Tambahkan model atau ukuran di kolom catatan bila ada.'),
        ('Bisakah datang langsung ke kantor pusat?', 'Kantor pusat kami berada di Glodok, Jakarta Barat, dan buka Senin sampai Sabtu. Hubungi kami terlebih dahulu agar tim dapat menyiapkan informasinya.'),
        ('Produk yang saya cari tidak ada di katalog.', 'Pilih “Lainnya” di formulir dan tuliskan kebutuhan Anda di kolom catatan.'),
        ('Apakah Panatek melayani pembeli di luar Jakarta?', 'Ya, melalui jaringan dealer di berbagai kota. Lihat halaman Dealer &amp; Service Center atau tanyakan dealer terdekat lewat WhatsApp.'),
    ], 'faq-umum', title='Pertanyaan umum', band=False)
    social_slot = '\n          <ul class="social-list" data-placeholder="data-dummy">' + ''.join(
        f'<li class="social-item">{icon(ic, "icon icon--lg")}<span class="social-item__name">{name}</span><span class="social-item__handle">{handle}</span></li>'
        for ic, name, handle in DUMMY['sosmed']) + '</ul>'
    social_head = head_center('Ikuti Panatek di media sosial', 'Kabar produk, tips, dan kegiatan terbaru Panatek.', 'sosmed-title', social_slot)
    sosmed = f'''    <!-- 8. Social Media -->
    <section class="section band social" id="media-sosial" aria-labelledby="sosmed-title">
      <div class="container">
{social_head}      </div>
    </section>
'''
    body = hero + info + lokasi + form + faq_html + sosmed
    return write_page('kontak', 'Kontak', 'Hubungi PT Panatek Mulya Sejahtera di Glodok, Jakarta Barat. Kirim permintaan penawaran lewat formulir atau WhatsApp.', 'kontak', body, 'slide-las', uses_map=True)


if __name__ == '__main__':
    built = [page_tentang(), page_produk(), *[page_product(p) for p in PRODUCTS], page_dealer(), page_artikel(),
             *[page_article(a) for a in ARTICLES], page_kontak()]
    for f in built:
        print('wrote', f.relative_to(ROOT))
