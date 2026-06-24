import easyocr

reader = easyocr.Reader(['en'])

result = reader.readtext('test.jpg')

for item in result:
    print(item[1])