from pdf2image import convert_from_path
import easyocr

reader_ro = easyocr.Reader(["ro", 'en'])      
reader_ru = easyocr.Reader(['ru', 'en'])

result_ro = reader_ro.readtext("temp.jpg")
result_ru = reader_ru.readtext("temp.jpg")

# Inlocuieste cu numele facturii tale
pdf_path = "test_data/semnate/AAX4418134.pdf"

# Converteste prima pagina din PDF in imagine
pages = convert_from_path(
    pdf_path,
    dpi=300,
    poppler_path=r"C:\Users\User\Downloads\Release-26.02.0-0\poppler-26.02.0\Library\bin"
)

image = pages[0]

# Salveaza temporar imaginea
image.save("temp.jpg", "JPEG")

print("=== Rezultat OCR (romana/engleza) ===")
for item in result_ro:
    print(item[1])

print("\n=== Rezultat OCR (rusa/engleza) ===")
for item in result_ru:
    print(item[1])