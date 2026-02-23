import os
from openpyxl import Workbook
import pdfplumber # Leitura de pdf!
import re
from datetime import datetime

def main():

    try:  
        # Lista arquivos e pastas do diretório atual
        directory = 'pdfs'
        files = os.listdir(directory)
        files_quanty = len(files)
    except Exception as e:
        print(f"An error ocurred: {e}")

    if files_quanty == 0:
        raise Exception("No files in the directory")

    try:
        wb = Workbook()
        ws = wb.active # aba atual
        ws.title = 'Pdfs imports'

        # cria 3 colunas
        ws['A1'] = 'Invoice #'
        ws['B1'] = 'Date'
        ws['C1'] = 'File Name'
        ws['D1'] = 'Status'
    except Exception as e:
        print(f"Não foi possível criar um arquivo excel: {e}")

    last_empty_line = 1
    while ws['A' + str(last_empty_line)].value is not None:
        last_empty_line += 1

    for file in files: 
        with pdfplumber.open(directory + "/" + file) as pdf:
            first_page = pdf.pages[0]
            pdf_text = first_page.extract_text()
            

            number_pattern = r'INVOICE #(\d+)'
            date_pattern = r'DATE (\d{2}/\d{2}/\d{4})'

            match_number = re.search(number_pattern, pdf_text) 
            match_date = re.search(date_pattern, pdf_text)

            if match_number:
                invoice_number = match_number.group(1) # retorna um objeto
                ws['A{}'.format(last_empty_line)] = invoice_number
            else:
                ws['A{}'.format(last_empty_line)] = "Coldnt't find Invoice number"

            if match_date:
                    invoice_date = match_date.group(1)
                    ws['B{}'.format(last_empty_line)] = invoice_number
            else:
                ws['B{}'.format(last_empty_line)] = "Coldnt't find Invoice number"

            ws['C{}'.format(last_empty_line)] = file
            ws['C{}'.format(last_empty_line)] = "Completed"

            last_empty_line += 1

    full_now = str(datetime.now()).replace(":", "-")
    dot_index = full_now.index(".")
    now = full_now[:dot_index]
    print(now)

    wb.save("Invoices - {}.xlsx".format(now))


if __name__  == "__main__":
    main()