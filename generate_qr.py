import qrcode

url = "https://cristiamsanchez.github.io/CristiamSanchez-CurriculumCS/"

qr = qrcode.make(url)
qr.save("cv_qr_estatico.png")

print("QR generado correctamente ✅")