import qrcode

# Direct link
url = "https://hydrogenro.com/go"

# Create QR code
qr = qrcode.QRCode(
    version=None,  # Auto-size
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # High correction
    box_size=20,  # Bigger = scans from farther
    border=4,
)

qr.add_data(url)
qr.make(fit=True)

# Create PNG
img = qr.make_image(fill_color="black", back_color="white")
img.save("hydrogenro_qr.png")
img.save("/Users/poorna/Downloads/hydrogenro_qr.png")

print("QR code created: hydrogenro_qr.png")

