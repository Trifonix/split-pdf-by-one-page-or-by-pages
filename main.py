import os
import PyPDF2

def split_pdf_by_pages(pages=None):
    # Ищем первый PDF-файл в текущей папке
    pdf_files = [f for f in os.listdir('.') if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print("В текущей папке не найдено PDF‑файлов.")
        return
    
    input_pdf = pdf_files[0]
    print(f"Обрабатывается файл: {input_pdf}")
    
    # Открываем PDF-файл
    with open(input_pdf, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        total_pages = len(pdf_reader.pages)
        print(f"Всего страниц в PDF: {total_pages}")
        
        # Если pages пустой — разбиваем на отдельные страницы
        if not pages:
            print("Разбиваем PDF на отдельные страницы...")
            for page_num in range(total_pages):
                output_pdf = PyPDF2.PdfWriter()
                output_pdf.add_page(pdf_reader.pages[page_num])
                
                output_filename = f"page_{page_num + 1}.pdf"
                with open(output_filename, 'wb') as output_file:
                    output_pdf.write(output_file)
                print(f"Создан файл: {output_filename}")
        else:
            # Разбиваем по указанным диапазонам
            print("Разбиваем PDF по указанным диапазонам страниц...")
            for i, page_range in enumerate(pages, start=1):
                output_pdf = PyPDF2.PdfWriter()
                
                # Обрабатываем одиночные страницы и диапазоны
                for item in page_range:
                    if isinstance(item, str) and '-' in item:
                        # Диапазон страниц (например, "3-4")
                        start, end = map(int, item.split('-'))
                        if start < 1 or end > total_pages or start > end:
                            print(f"Ошибка: недопустимый диапазон {item}. Пропускаем.")
                            continue
                        for page_num in range(start - 1, end):
                            output_pdf.add_page(pdf_reader.pages[page_num])
                    elif isinstance(item, int):
                        # Одиночная страница
                        if 1 <= item <= total_pages:
                            output_pdf.add_page(pdf_reader.pages[item - 1])
                        else:
                            print(f"Ошибка: страница {item} вне диапазона. Пропускаем.")
                    else:
                        print(f"Ошибка: некорректный формат {item}. Пропускаем.")
                
                if output_pdf.pages:  # Если есть страницы для записи
                    output_filename = f"part_{i}.pdf"
                    with open(output_filename, 'wb') as output_file:
                        output_pdf.write(output_file)
                    print(f"Создан файл: {output_filename} (страницы {page_range})")

# Пример использования:
# Разбить на отдельные файлы по указанным диапазонам

split_pdf_by_pages([ [1, 2], [3], [4, 5] ])

# Или разбить каждую страницу на отдельный файл
# split_pdf_by_pages()
