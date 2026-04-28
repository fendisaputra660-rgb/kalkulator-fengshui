from flask import Flask, render_template, request

app = Flask(__name__)


mitos_nasihat = {
    'Monkey': 'Hindari membuat keputusan keuangan besar secara impulsif tahun ini.',
    'Rooster': 'Elemen tahun ini sangat mendukung kariermu. Hindari bersikap keras kepala.',
    'Dog': 'Tahun yang penuh kedamaian batin. Hindari terlalu sering begadang.',
    'Pig': 'Rezeki datang tak terduga. Hindari meminjamkan uang dalam jumlah besar.',
    'Mouse': 'Kecerdasanmu membawa peluang. Hindari bergosip di tempat kerja.',
    'Ox': 'Kerja keras membuahkan hasil. Hindari sifat terlalu kaku.',
    'Tiger': 'Pesonamu di puncak. Jangan terburu-buru dalam menjalin hubungan baru.',
    'Rabbit': 'Tepat untuk belajar hal baru. Hindari bersikap pasif jika ada peluang.',
    'Dragon': 'Ide kreatifmu dihargai. Jangan biarkan kesombongan merusak kerja sama.',
    'Snake': 'Intuisi sedang tajam. Hindari mengabaikan detail kecil dalam dokumen.',
    'Horse': 'Banyak perjalanan menantimu. Hindari kelelahan ekstrem, ingat istirahat.',
    'Goat': 'Dukungan keluarga kuat. Hindari memendam masalah sendirian.'
}

makna_angka_nama = {
    1: "Pemimpin alami, mandiri, dan penuh inisiatif.",
    2: "Penuh kedamaian, kooperatif, dan pendengar yang baik.",
    3: "Sangat kreatif, ekspresif, dan pandai bergaul.",
    4: "Pekerja keras, stabil, dan sangat bisa diandalkan.",
    5: "Berjiwa petualang, dinamis, dan mencintai kebebasan.",
    6: "Penuh kasih sayang, pelindung, dan penyayang keluarga.",
    7: "Pemikir dalam, analitis, dan memiliki spiritualitas tinggi.",
    8: "Ambisius, berorientasi pada kesuksesan dan pencapaian materi.",
    9: "Humanis, bijaksana, dan memiliki empati yang luar biasa."
}


fengshui_rumah = {
    1: {'makna': 'Awal Baru & Karir', 'desain': 'Gunakan elemen Air (akuarium/kolam kecil) di ruang tamu. Hindari terlalu banyak warna merah.'},
    2: {'makna': 'Harmoni & Cinta', 'desain': 'Gunakan dekorasi berpasangan (2 bantal, 2 kursi). Warna pastel dan pencahayaan hangat sangat dianjurkan.'},
    3: {'makna': 'Keluarga & Kreativitas', 'desain': 'Perbanyak elemen Kayu (tanaman hias indoor). Pastikan ruang tengah luas untuk berkumpul.'},
    4: {'makna': 'Stabilitas & Keamanan', 'desain': 'Fokus pada fondasi. Gunakan elemen Tanah (keramik, kristal, pot tanah liat) berbentuk persegi.'},
    5: {'makna': 'Petualangan & Perubahan', 'desain': 'Buat ruang yang fleksibel dan tidak terlalu padat barang. Warna-warna cerah akan membawa hoki.'},
    6: {'makna': 'Kasih Sayang & Simpati', 'desain': 'Rumah ini butuh kehangatan. Gunakan karpet lembut, warna netral, dan pastikan dapur selalu bersih (pusat rezeki).'},
    7: {'makna': 'Spiritualitas & Ketenangan', 'desain': 'Sediakan sudut khusus untuk bersantai/meditasi. Gunakan elemen Logam (dekorasi besi/emas) dan warna putih.'},
    8: {'makna': 'Kekayaan & Kelimpahan', 'desain': 'Angka paling hoki! Pintu utama harus terbuka lebar tanpa halangan. Taruh simbol air mengalir di dekat pintu masuk.'},
    9: {'makna': 'Kesuksesan & Ketenaran', 'desain': 'Perbanyak elemen Api (pencahayaan yang terang, lilin, aksen warna merah/ungu). Cocok untuk menjamu tamu.'}
}


def hitung_zodiak(hari, bulan):
    if (bulan == 3 and hari >= 21) or (bulan == 4 and hari <= 19): return 'Aries ♈'
    elif (bulan == 4 and hari >= 20) or (bulan == 5 and hari <= 20): return 'Taurus ♉'
    elif (bulan == 5 and hari >= 21) or (bulan == 6 and hari <= 20): return 'Gemini ♊'
    elif (bulan == 6 and hari >= 21) or (bulan == 7 and hari <= 22): return 'Cancer ♋'
    elif (bulan == 7 and hari >= 23) or (bulan == 8 and hari <= 22): return 'Leo ♌'
    elif (bulan == 8 and hari >= 23) or (bulan == 9 and hari <= 22): return 'Virgo ♍'
    elif (bulan == 9 and hari >= 23) or (bulan == 10 and hari <= 22): return 'Libra ♎'
    elif (bulan == 10 and hari >= 23) or (bulan == 11 and hari <= 21): return 'Scorpio ♏'
    elif (bulan == 11 and hari >= 22) or (bulan == 12 and hari <= 21): return 'Sagittarius ♐'
    elif (bulan == 12 and hari >= 22) or (bulan == 1 and hari <= 19): return 'Capricorn ♑'
    elif (bulan == 1 and hari >= 20) or (bulan == 2 and hari <= 18): return 'Aquarius ♒'
    elif (bulan == 2 and hari >= 19) or (bulan == 3 and hari <= 20): return 'Pisces ♓'
    return 'Tidak valid'

def hitung_digit_tunggal(teks):
    angka_saja = [int(karakter) for karakter in teks if karakter.isdigit()]
    
    if not angka_saja: 
        return 0
        
    total = sum(angka_saja)
    
    while total > 9:
        total = sum(int(digit) for digit in str(total))
        
    return total

@app.route('/', methods=['GET', 'POST'])
def kalkulator_fengshui():
    hasil = {}
    
    if request.method == 'POST':
        try:
            nama = request.form['nama']
            hari = int(request.form['hari'])
            bulan = int(request.form['bulan'])
            tahun = int(request.form['tahun'])
            nomor_rumah = request.form['nomor_rumah']

            nama_tanpa_spasi = nama.replace(" ", "")
            jumlah_huruf = len(nama_tanpa_spasi)
            daftar_elemen = ['Logam ⚙️', 'Air 💧', 'Kayu 🌳', 'Api 🔥', 'Tanah 🌍']
            elemen_nama = daftar_elemen[jumlah_huruf % 5]
            angka_nama = jumlah_huruf % 9 or 9
            makna_nama = makna_angka_nama.get(angka_nama)

            
            daftar_shio = [
                'Monkey', 'Rooster', 'Dog', 'Pig', 
                'Mouse', 'Ox', 'Tiger', 'Rabbit', 
                'Dragon', 'Snake', 'Horse', 'Goat'
            ]
            shio = daftar_shio[tahun % 12]
            
            nama_file_gambar = f"{shio.lower()}.png"

            angka_terakhir_thn = tahun % 10
            if angka_terakhir_thn in [0, 1]: elemen_lahir = 'Logam ⚙️'
            elif angka_terakhir_thn in [2, 3]: elemen_lahir = 'Air 💧'
            elif angka_terakhir_thn in [4, 5]: elemen_lahir = 'Kayu 🌳'
            elif angka_terakhir_thn in [6, 7]: elemen_lahir = 'Api 🔥'
            else: elemen_lahir = 'Tanah 🌍'
            
            zodiak = hitung_zodiak(hari, bulan)
            mitos = mitos_nasihat.get(shio, '')

            angka_rumah = hitung_digit_tunggal(nomor_rumah)
            data_rumah = fengshui_rumah.get(angka_rumah, {'makna': 'Netral', 'desain': 'Pastikan rumah selalu bersih, sirkulasi udara lancar, dan terang.'})


            hasil = {
                'nama_asli': nama, 'elemen_nama': elemen_nama, 'makna_nama': makna_nama,
                'tanggal': f"{hari}/{bulan}/{tahun}", 'shio': shio, 
                'gambar_shio': nama_file_gambar, 
                'elemen_lahir': elemen_lahir,
                'zodiak': zodiak, 'mitos': mitos,
                'nomor_rumah_asli': nomor_rumah, 'angka_rumah': angka_rumah,
                'makna_rumah': data_rumah['makna'], 'desain_rumah': data_rumah['desain']
            }
                
        except ValueError:
            hasil = {'error': "Mohon pastikan semua form diisi dengan benar."}

    return render_template('index.html', hasil=hasil)

if __name__ == '__main__':
    app.run(debug=True)