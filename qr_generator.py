import qrcode

data = "https://www.linkedin.com/in/jagadeesh-kumar-b-5a5b08228?utm_source=share_via&utm_content=profile&utm_medium=member_android"

qr = qrcode.make(data)
qr.save("qrcode.png")

print("QR Code generated successfully!")