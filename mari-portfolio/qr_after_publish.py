# Установите библиотеку: pip install qrcode[pil]
# Замените URL на опубликованный адрес вашего сайта.
import qrcode
SITE_URL = "ВСТАВЬТЕ_ПУБЛИЧНУЮ_ССЫЛКУ_НА_САЙТ"
img = qrcode.make(SITE_URL)
img.save("qr_code.png")
print("QR-код сохранён в qr_code.png")
