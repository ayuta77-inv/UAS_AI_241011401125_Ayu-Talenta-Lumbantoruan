from flask import Flask, render_template, request

app = Flask(__name__)

# ==============================================================================
# 1. BASIS PENGETAHUAN: 12 FAKTA / GEJALA (MINIMAL 10)
# ==============================================================================
FAKTA_GEJALA = [
    {"id": "F01", "kode": "G01", "nama": "Perokok aktif rutin (kebiasaan merokok sendiri)"},
    {"id": "F02", "kode": "G02", "nama": "Konsumsi rokok tinggi (>= 10 batang/hari)"},
    {"id": "F03", "kode": "G03", "nama": "Paparan asap rokok pasif di tempat kerja / ruang tertutup"},
    {"id": "F04", "kode": "G04", "nama": "Paparan asap rokok pasif di rumah / perjalanan harian"},
    {"id": "F05", "kode": "G05", "nama": "Durasi kebiasaan atau paparan asap sudah >= 3 tahun"},
    {"id": "F06", "kode": "G06", "nama": "Batuk kering atau batuk berulang pada pagi hari"},
    {"id": "F07", "kode": "G07", "nama": "Batuk berdahak yang sering muncul"},
    {"id": "F08", "kode": "G08", "nama": "Tenggorokan terasa kering, gatal, atau serak berulang"},
    {"id": "F09", "kode": "G09", "nama": "Mudah lelah atau napas terasa berat saat beraktivitas kerja"},
    {"id": "F10", "kode": "G10", "nama": "Sesak napas saat menaiki tangga atau berjalan cepat"},
    {"id": "F11", "kode": "G11", "nama": "Nyeri atau rasa tidak nyaman di dada saat bernapas/batuk"},
    {"id": "F12", "kode": "G12", "nama": "Mengi (bunyi napas 'ngik') atau dahak bercampur darah"},
]

OPSI_KEYAKINAN = [
    (0.0, "Tidak dialami / Tidak yakin (0.0)"),
    (0.2, "Sangat tidak yakin / Jarang sekali (0.2)"),
    (0.4, "Kurang yakin (0.4)"),
    (0.6, "Cukup yakin (0.6)"),
    (0.8, "Yakin (0.8)"),
    (1.0, "Sangat yakin / Pasti dialami (1.0)"),
]

SUMBER_BOBOT_CF = (
    "Pengetahuan gejala dan faktor risiko disusun dari kajian literatur: Hidayat & Gumilang (2017) tentang "
    "sistem pakar penyakit akibat rokok, serta Njoo dkk. tentang sistem pakar ISPA yang menyebut perokok aktif "
    "sebagai kelompok rentan. Nilai CF_pakar tiap aturan adalah estimasi penulis berdasarkan kekuatan hubungan "
    "faktor risiko/gejala terhadap tingkat risiko (semakin spesifik atau berat kombinasi gejala, semakin tinggi "
    "bobotnya) dan belum divalidasi oleh pakar medis/K3. CF fakta berasal dari tingkat keyakinan pengguna "
    "(0.0-1.0). Dalam satu aturan, operator AND memakai min dan OR memakai max; CF aturan = CF kondisi x CF_pakar; "
    "beberapa aturan yang menuju kesimpulan sama digabung dengan CF_gabungan = CF1 + CF2 x (1 - CF1) "
    "(Shortliffe & Buchanan, 1975)."
)

# ==============================================================================
# 2. BASIS PENGETAHUAN: 5 KESIMPULAN TINGKAT RISIKO (MINIMAL 5)
# ==============================================================================
KESIMPULAN_INFO = {
    "K1": {
        "kode": "K1",
        "tingkat": "Risiko Sangat Rendah (Kondisi Awal Relatif Aman)",
        "badge": "safe",
        "prioritas": 1,
        "ringkasan": "Paparan asap rokok dan keluhan pernapasan awal masih rendah atau belum terdeteksi signifikan.",
        "pencegahan": [
            "Pertahankan lingkungan kerja dan rumah bebas asap rokok.",
            "Jaga hidrasi air putih, istirahat cukup, dan olahraga ringan secara rutin.",
            "Lakukan pemantauan mandiri bila muncul perubahan pola napas atau batuk berkepanjangan.",
        ],
    },
    "K2": {
        "kode": "K2",
        "tingkat": "Risiko Rendah (Perlu Edukasi & Pencegahan Dini)",
        "badge": "low",
        "prioritas": 2,
        "ringkasan": "Terdapat paparan rokok ringan atau keluhan awal ringan yang perlu diwaspadai sejak dini.",
        "pencegahan": [
            "Kurangi paparan asap rokok pasif di area kerja atau gunakan masker bila terhindarkan.",
            "Jika perokok aktif, mulai catat dan batasi jumlah batang per hari secara bertahap.",
            "Perhatikan keluhan batuk atau serak selama lebih dari 2 minggu.",
        ],
    },
    "K3": {
        "kode": "K3",
        "tingkat": "Risiko Sedang (Perlu Pengendalian Paparan & Evaluasi)",
        "badge": "medium",
        "prioritas": 3,
        "ringkasan": "Kombinasi paparan aktif/pasif dan gejala pernapasan awal menunjukkan tingkat risiko menengah.",
        "pencegahan": [
            "Hindari ruangan tertutup yang dipenuhi asap rokok saat jam kerja maupun istirahat.",
            "Kurangi intensitas merokok secara terukur dan tingkatkan pemulihan istirahat.",
            "Jadwalkan pemeriksaan kesehatan rutin ke klinik/fasilitas kesehatan terdekat.",
        ],
    },
    "K4": {
        "kode": "K4",
        "tingkat": "Risiko Tinggi (Disarankan Pemeriksaan Fasilitas Kesehatan)",
        "badge": "high",
        "prioritas": 4,
        "ringkasan": "Paparan berulang/jangka panjang disertai gejala pernapasan yang lebih nyata memerlukan perhatian serius.",
        "pencegahan": [
            "Segera kurangi atau hentikan paparan asap rokok langsung maupun tidak langsung.",
            "Batasi aktivitas fisik berat yang memicu sesak atau kelelahan berlebih.",
            "Segera periksakan diri ke dokter/tenaga kesehatan untuk evaluasi medis lebih lanjut.",
        ],
    },
    "K5": {
        "kode": "K5",
        "tingkat": "Waspada Tanda Bahaya (Segera Periksa Medis)",
        "badge": "critical",
        "prioritas": 5,
        "ringkasan": "Terdeteksi gejala peringatan yang berpotensi serius pada saluran napas atau dada.",
        "pencegahan": [
            "Hentikan paparan asap rokok segera dan hindari aktivitas berat.",
            "Segera kunjungi fasilitas kesehatan/UGD terdekat bila keluhan memberat atau muncul nyeri dada/sesak/mengi.",
            "Hasil sistem ini hanya skrining awal akademik dan tidak menggantikan diagnosis dokter.",
        ],
    },
}

# ==============================================================================
# 3. BASIS ATURAN: 12 ATURAN IF-THEN + BOBOT PAKAR (CF_pakar) (MINIMAL 10)
# ==============================================================================
ATURAN_CF = [
    {
        "id": "R01",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F01", "F02"],
        "kesimpulan": "K4",
        "cf_pakar": 0.80,
        "deskripsi": "Perokok aktif rutin DAN konsumsi tinggi (>= 10 batang/hari)",
    },
    {
        "id": "R02",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F01", "F05", "F06"],
        "kesimpulan": "K4",
        "cf_pakar": 0.85,
        "deskripsi": "Perokok aktif rutin DAN durasi >= 3 tahun DAN batuk pagi/kering",
    },
    {
        "id": "R03",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F03", "F08"],
        "kesimpulan": "K2",
        "cf_pakar": 0.65,
        "deskripsi": "Paparan asap pasif di tempat kerja DAN tenggorokan kering/gatal/serak",
    },
    {
        "id": "R04",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F03", "F04", "F05"],
        "kesimpulan": "K3",
        "cf_pakar": 0.75,
        "deskripsi": "Paparan pasif di tempat kerja DAN di rumah/perjalanan DAN durasi >= 3 tahun",
    },
    {
        "id": "R05",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F01", "F07"],
        "kesimpulan": "K3",
        "cf_pakar": 0.75,
        "deskripsi": "Perokok aktif rutin DAN batuk berdahak sering muncul",
    },
    {
        "id": "R06",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F03", "F06", "F09"],
        "kesimpulan": "K3",
        "cf_pakar": 0.70,
        "deskripsi": "Paparan pasif di tempat kerja DAN batuk pagi/kering DAN mudah lelah saat kerja",
    },
    {
        "id": "R07",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F01", "F09"],
        "kesimpulan": "K3",
        "cf_pakar": 0.72,
        "deskripsi": "Perokok aktif rutin DAN mudah lelah saat aktivitas kerja",
    },
    {
        "id": "R08",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F09", "F10"],
        "kesimpulan": "K4",
        "cf_pakar": 0.82,
        "deskripsi": "Mudah lelah saat kerja DAN sesak napas saat naik tangga/jalan cepat",
    },
    {
        "id": "R09",
        "kategori": "Aturan Utama",
        "operator": "AND",
        "kondisi": ["F07", "F10"],
        "kesimpulan": "K4",
        "cf_pakar": 0.85,
        "deskripsi": "Batuk berdahak sering muncul DAN sesak napas saat aktivitas",
    },
    {
        "id": "R10",
        "kategori": "Tanda Bahaya (Red Flag)",
        "operator": "OR",
        "kondisi": ["F11", "F12"],
        "kesimpulan": "K5",
        "cf_pakar": 0.90,
        "deskripsi": "Nyeri/tidak nyaman di dada ATAU mengi / dahak bercampur darah",
    },
    {
        "id": "R11",
        "kategori": "Aturan Dasar",
        "operator": "OR",
        "kondisi": ["F01", "F03", "F04"],
        "kesimpulan": "K2",
        "cf_pakar": 0.55,
        "deskripsi": "Memiliki salah satu paparan aktif atau pasif rokok",
    },
    {
        "id": "R12",
        "kategori": "Aturan Dasar",
        "operator": "OR",
        "kondisi": ["F06", "F08"],
        "kesimpulan": "K2",
        "cf_pakar": 0.50,
        "deskripsi": "Keluhan awal ringan berupa batuk pagi/kering ATAU tenggorokan kering/serak",
    },
]

# Preset skenario untuk memudahkan pengujian dan demonstrasi
PRESET_SKENARIO = {
    "aman": {
        "label": "Uji 1: Tanpa Paparan & Gejala (K1)",
        "nama": "Sari M.",
        "peran": "Staf administrasi kantor",
        "nilai": {},
    },
    "pasif_k2": {
        "label": "Uji 2: Pasif Kerja + Tenggorokan Serak (K2)",
        "nama": "Rian P.",
        "peran": "Operator gudang",
        "nilai": {"F03": 0.8, "F08": 0.6},
    },
    "aktif_k3": {
        "label": "Uji 3: Perokok Aktif + Batuk Berdahak (K3)",
        "nama": "Dedi K.",
        "peran": "Teknisi lapangan",
        "nilai": {"F01": 0.8, "F07": 0.8},
    },
    "tinggi_k4": {
        "label": "Uji 4: Aktif >= 10 Batang + Durasi >= 3 Thn + Batuk Pagi (K4)",
        "nama": "Hendra W.",
        "peran": "Driver operasional",
        "nilai": {"F01": 0.8, "F02": 0.8, "F05": 0.8, "F06": 0.8},
    },
    "bahaya_k5": {
        "label": "Uji 5: Gejala Nyeri Dada / Red Flag (K5)",
        "nama": "Tono A.",
        "peran": "Pekerja shift pabrik",
        "nilai": {"F01": 0.8, "F09": 0.6, "F11": 0.8},
    },
        "redflag_rendah": {
        "label": "Uji 6: Red Flag dengan Keyakinan Rendah (K5 diprioritaskan)",
        "nama": "Budi S.",
        "peran": "Driver operasional",
        "nilai": {"F01": 1.0, "F02": 1.0, "F05": 1.0, "F06": 1.0, "F11": 0.2},
    },
    "semua_maks": {
        "label": "Uji 7: Semua Gejala Maksimum (1.0)",
        "nama": "Eko T.",
        "peran": "Operator mesin",
        "nilai": {f"F{i:02d}": 1.0 for i in range(1, 13)},
    },
}


def gabungkan_cf(cf1: float, cf2: float) -> float:
    """Menggabungkan dua nilai Certainty Factor positif menggunakan rumus standar MYCIN/CF."""
    return round(cf1 + cf2 * (1.0 - cf1), 4)


def jalankan_forward_chaining(fakta_user: dict[str, float]) -> dict:
    """
    Menjalankan inferensi Forward Chaining + Certainty Factor (CF).
    - Jika operator == 'AND': nilai CF kondisi = min(CF fakta terpilih)
    - Jika operator == 'OR' : nilai CF kondisi = max(CF fakta terpilih)
    """
    fakta_map = {f["id"]: f for f in FAKTA_GEJALA}
    fakta_terpenuhi = {fid: val for fid, val in fakta_user.items() if val > 0.0}
    fakta_tidak_aktif = [
        {"id": f["id"], "kode": f["kode"], "nama": f["nama"], "cf_user": fakta_user[f["id"]]}
        for f in FAKTA_GEJALA
        if fakta_user[f["id"]] == 0.0
    ]

    aturan_aktif = []
    aturan_tidak_aktif = []
    langkah_inferensi = []
    skor_per_kesimpulan = {}

    for aturan in ATURAN_CF:
        kondisi_ids = aturan["kondisi"]
        op = aturan["operator"]

        if op == "AND":
            terpenuhi = all(fid in fakta_terpenuhi for fid in kondisi_ids)
            if terpenuhi:
                vals = [fakta_terpenuhi[fid] for fid in kondisi_ids]
                cf_kondisi = round(min(vals), 4)
                cf_aturan = round(cf_kondisi * aturan["cf_pakar"], 4)

                kes_id = aturan["kesimpulan"]
                if kes_id not in skor_per_kesimpulan:
                    skor_per_kesimpulan[kes_id] = cf_aturan
                    metode_gabung = f"Inisialisasi CF = {cf_aturan:.4f}"
                else:
                    cf_lama = skor_per_kesimpulan[kes_id]
                    cf_baru = gabungkan_cf(cf_lama, cf_aturan)
                    skor_per_kesimpulan[kes_id] = cf_baru
                    metode_gabung = f"Kombinasi CF: {cf_lama:.4f} + {cf_aturan:.4f}*(1 - {cf_lama:.4f}) = {cf_baru:.4f}"

                aturan_aktif.append({
                    **aturan,
                    "cf_kondisi": cf_kondisi,
                    "cf_hasil": cf_aturan,
                    "detail_fakta": [f"{fid} (CF={fakta_terpenuhi[fid]:.1f})" for fid in kondisi_ids],
                })
                langkah_inferensi.append(
                    f"[{aturan['id']}] AKTIF (AND): min({', '.join(f'{v:.1f}' for v in vals)}) = {cf_kondisi:.4f} "
                    f"x CF_pakar({aturan['cf_pakar']:.2f}) = {cf_aturan:.4f} -> {kes_id} | {metode_gabung}"
                )
            else:
                aturan_tidak_aktif.append(aturan["id"])
                langkah_inferensi.append(
                    f"[{aturan['id']}] Tidak aktif (AND): tidak semua fakta {', '.join(kondisi_ids)} bernilai CF > 0."
                )

        elif op == "OR":
            vals = [fakta_terpenuhi[fid] for fid in kondisi_ids if fid in fakta_terpenuhi]
            if vals:
                cf_kondisi = round(max(vals), 4)
                cf_aturan = round(cf_kondisi * aturan["cf_pakar"], 4)

                kes_id = aturan["kesimpulan"]
                if kes_id not in skor_per_kesimpulan:
                    skor_per_kesimpulan[kes_id] = cf_aturan
                    metode_gabung = f"Inisialisasi CF = {cf_aturan:.4f}"
                else:
                    cf_lama = skor_per_kesimpulan[kes_id]
                    cf_baru = gabungkan_cf(cf_lama, cf_aturan)
                    skor_per_kesimpulan[kes_id] = cf_baru
                    metode_gabung = f"Kombinasi CF: {cf_lama:.4f} + {cf_aturan:.4f}*(1 - {cf_lama:.4f}) = {cf_baru:.4f}"

                terpenuhi_list = [f"{fid} (CF={fakta_terpenuhi[fid]:.1f})" for fid in kondisi_ids if fid in fakta_terpenuhi]
                aturan_aktif.append({
                    **aturan,
                    "cf_kondisi": cf_kondisi,
                    "cf_hasil": cf_aturan,
                    "detail_fakta": terpenuhi_list,
                })
                langkah_inferensi.append(
                    f"[{aturan['id']}] AKTIF (OR): max({', '.join(f'{v:.1f}' for v in vals)}) = {cf_kondisi:.4f} "
                    f"x CF_pakar({aturan['cf_pakar']:.2f}) = {cf_aturan:.4f} -> {kes_id} | {metode_gabung}"
                )
            else:
                aturan_tidak_aktif.append(aturan["id"])
                langkah_inferensi.append(
                    f"[{aturan['id']}] Tidak aktif (OR): tidak ada fakta {', '.join(kondisi_ids)} yang bernilai CF > 0."
                )

    red_flag_aktif = any(r["id"] == "R10" for r in aturan_aktif)

    if not skor_per_kesimpulan:
        kesimpulan_utama = {
            **KESIMPULAN_INFO["K1"],
            "cf_akhir": 0.80,
            "persen_keyakinan": 80.0,
        }
        langkah_inferensi.append(
            "[DEFAULT] Tidak ada fakta paparan/gejala (CF > 0) yang aktif -> Menetapkan kesimpulan K1 (Risiko Sangat Rendah) dengan CF = 0.8000."
        )
    else:
        if red_flag_aktif and "K5" in skor_per_kesimpulan:
            kes_terbaik_id = "K5"
            langkah_inferensi.append(
                "[PRIORITAS] Aturan tanda bahaya R10 aktif -> K5 ditetapkan sebagai kesimpulan utama "
                "terlepas dari CF kesimpulan lain."
            )
        else:
            kes_terbaik_id = max(
                skor_per_kesimpulan.keys(),
                key=lambda k: (skor_per_kesimpulan[k], KESIMPULAN_INFO[k]["prioritas"])
            )
        cf_akhir = skor_per_kesimpulan[kes_terbaik_id]
        kesimpulan_utama = {
            **KESIMPULAN_INFO[kes_terbaik_id],
            "cf_akhir": cf_akhir,
            "persen_keyakinan": round(cf_akhir * 100, 2),
        }

    ringkasan_fakta = [
        {
            "id": fid,
            "kode": fakta_map[fid]["kode"],
            "nama": fakta_map[fid]["nama"],
            "cf_user": val,
        }
        for fid, val in fakta_terpenuhi.items()
    ]

    ringkasan_kesimpulan = [
        {
            **KESIMPULAN_INFO[kid],
            "cf_akhir": skor,
            "persen_keyakinan": round(skor * 100, 2),
        }
        for kid, skor in sorted(
            skor_per_kesimpulan.items(),
            key=lambda item: (item[1], KESIMPULAN_INFO[item[0]]["prioritas"]),
            reverse=True,
        )
    ]

    return {
        "ringkasan_fakta": ringkasan_fakta,
        "fakta_tidak_aktif": fakta_tidak_aktif,
        "aturan_aktif": aturan_aktif,
        "aturan_tidak_aktif": aturan_tidak_aktif,
        "red_flag_aktif": red_flag_aktif,
        "langkah_inferensi": langkah_inferensi,
        "kesimpulan_utama": kesimpulan_utama,
        "ringkasan_kesimpulan": ringkasan_kesimpulan,
        "sumber_bobot": SUMBER_BOBOT_CF,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    errors = []
    hasil = None
    selected_values = {f["id"]: 0.0 for f in FAKTA_GEJALA}
    nama_responden = ""
    peran_kerja = ""

    preset_key = request.args.get("preset")
    if request.method == "GET" and preset_key in PRESET_SKENARIO:
        preset = PRESET_SKENARIO[preset_key]
        nama_responden = preset["nama"]
        peran_kerja = preset["peran"]
        for fid, val in preset["nilai"].items():
            if fid in selected_values:
                selected_values[fid] = val

    if request.method == "POST":
        nama_responden = request.form.get("nama_responden", "").strip()
        peran_kerja = request.form.get("peran_kerja", "").strip()

        if not nama_responden:
            errors.append("Nama atau inisial pengguna wajib diisi.")
        elif len(nama_responden) < 2:
            errors.append("Nama atau inisial pengguna minimal 2 karakter.")

        if not peran_kerja:
            errors.append("Jenis pekerjaan / peran kerja wajib diisi (misalnya: staf kantor, operator lapangan, driver).")

        valid_cf_set = {val for val, _ in OPSI_KEYAKINAN}

        for f in FAKTA_GEJALA:
            fid = f["id"]
            raw_val = request.form.get(fid, "0.0")
            try:
                val = float(raw_val)
                if val not in valid_cf_set or not (0.0 <= val <= 1.0):
                    errors.append(f"Nilai keyakinan pada {f['kode']} tidak valid.")
                else:
                    selected_values[fid] = val
            except ValueError:
                errors.append(f"Format input pada {f['kode']} harus berupa angka desimal 0.0 - 1.0.")

        if not errors:
            hasil = jalankan_forward_chaining(selected_values)
            hasil["nama_responden"] = nama_responden
            hasil["peran_kerja"] = peran_kerja

    return render_template(
        "index.html",
        fakta_gejala=FAKTA_GEJALA,
        opsi_keyakinan=OPSI_KEYAKINAN,
        selected_values=selected_values,
        nama_responden=nama_responden,
        peran_kerja=peran_kerja,
        errors=errors,
        hasil=hasil,
        preset_skenario=PRESET_SKENARIO,
        total_aturan=len(ATURAN_CF),
        total_kesimpulan=len(KESIMPULAN_INFO),
    )


if __name__ == "__main__":
    app.run(debug=True)