import qrcode

def generate_qr():
    print("=== QR CODE GENERATOR ===")

    data = input("Enter text or URL: ").strip()

    if data == "":
        print("❌ Input cannot be empty")
        return

    filename = input("Enter filename (without extension): ").strip()

    if filename == "":
        filename = "qrcode"

    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="purple", back_color="white")

    file_path = f"{filename}.png"
    img.save(file_path)

    print(f"✅ QR Code generated and saved as {file_path}")


if __name__ == "__main__":
    generate_qr()