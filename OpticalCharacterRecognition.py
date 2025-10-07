# -*- coding: utf-8 -*-
import pytesseract

# Use Linux tesseract binary (installed via apt)
pytesseract.pytesseract.tesseract_cmd = r"/usr/bin/tesseract"

# Path to tessdata on Raspberry Pi (adjust if needed)
tessdata_dir_config = '--tessdata-dir "/usr/share/tesseract-ocr/5/tessdata"'

def ocr(plate):
    text = pytesseract.image_to_string(plate, config=tessdata_dir_config, lang="eng")
    return text

def check_if_string_in_file(file_name, string_to_search):
    with open(file_name, 'r') as read_obj:
        for line in read_obj:
            if string_to_search in line:
                return True
    return False
