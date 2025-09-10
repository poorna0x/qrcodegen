import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import CircleModuleDrawer

# Direct link
url = "https://hydrogenro.com/go2"

# Create QR code
qr = qrcode.QRCode(
    version=None,  # Auto-size
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=20,   # Size of each box
    border=4,
)

qr.add_data(url)
qr.make(fit=True)

# Generate QR code with circular dot style
img = qr.make_image(
    image_factory=StyledPilImage,
    module_drawer=CircleModuleDrawer(),  # Circular "dot-like" modules
    fill_color="black",
    back_color="white"
)

# Save the QR code
img.save("hydrogenro-qr-final.png")
img.save("/Users/poorna/Downloads/hydrogenro-qr-final.png")
print("Circular dot-style QR code created: hydrogenro_dot_qr.png")