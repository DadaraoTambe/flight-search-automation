from openpyxl import Workbook

def write_to_excel(data, file_path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Flight Results"

    if not data:
        wb.save(file_path)
        return

    # Write headers
    ws.append(data[0].keys())

    # Write rows
    for row in data:
        ws.append(row.values())

    wb.save(file_path)
