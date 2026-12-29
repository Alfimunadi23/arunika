s=open('../situs/index.html',encoding='utf-8',newline='').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r('<meta charset="utf-8">','''<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; manifest-src 'self'; base-uri 'none'; form-action 'none'">''')
r("<script>if('serviceWorker'in navigator&&location.protocol=='https:')navigator.serviceWorker.register('sw.js').catch(()=>{})</script>\n",'')
r('<link rel="manifest" href="manifest.webmanifest">','')
# pengingat muncul sebagai notifikasi sistem bila jendela sedang tidak dipakai
r("function toast(s,u){","function toast(s,u){if(!document.hasFocus())try{const n=new Notification('Arunika',{body:s,silent:true});n.onclick=()=>window.focus()}catch{}")
r("<li>Agar terbuka seperti aplikasi, pilih Tambahkan ke Layar Utama di menu browser HP Anda.</li><li>Di HP, suara fokus bisa berhenti saat layar terkunci.</li>","<li>Aplikasi ini jalan tanpa internet. Data tidak otomatis sama dengan versi web. Untuk memindahkannya, pakai Salin cadangan dan Pulihkan di Setelan.</li>")
r("Alarm dan pengingat hanya berbunyi selama halaman ini terbuka.","Alarm dan pengingat berbunyi selama aplikasi terbuka, termasuk saat jendelanya diperkecil. Kalau jendela ditutup, aplikasinya berhenti.")
r("Data di browser hilang jika riwayat atau data situs dihapus. Buat cadangan lewat Setelan, terutama sebelum ganti perangkat.","Data tersimpan di laptop ini saja. Buat cadangan lewat Setelan, terutama sebelum ganti perangkat.")
r("Halaman ini tidak memasang iklan atau pelacak.","Aplikasi ini tidak memasang iklan atau pelacak.")
r("Tugas, catatan, dan jurnal Anda tidak ditampilkan kepada pengunjung lain.","Tugas, catatan, dan jurnal Anda tidak dikirim ke mana pun.")
r("Apa yang Anda tulis tidak terlihat oleh pengunjung lain.","Apa yang Anda tulis hanya tersimpan di laptop ini.")
r("Data Anda tersimpan di browser ini saja. Buat cadangan lewat Setelan agar tidak hilang.","Data Anda tersimpan di laptop ini. Buat cadangan lewat Setelan agar tidak hilang.")
s=s.replace('Browser menolak','Aplikasi gagal')
open('app/web/index.html','w',encoding='utf-8',newline='').write(s)
