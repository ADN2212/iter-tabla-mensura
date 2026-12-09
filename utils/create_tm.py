from utils.bearing_and_distance import bearing_and_distance
from openpyxl.styles import Font, Border, Side, Alignment
from openpyxl.utils import get_column_letter

thousands_format = '#,##0.00'
cell_font = Font(name = "Arial", size = 11)
border_side = Side(border_style = "thin")
center_alignment = Alignment(horizontal = "center")
all_borders = Border(top = border_side, left = border_side, right = border_side, bottom = border_side)

def format_table(sheet, base_row, base_column, length):
	for row in sheet.iter_rows(min_row = base_row, max_row = base_row + 1, min_col = base_column, max_col = base_column + 4):
		for cell in row:
			cell.font = Font(name = "Arial", size = 12, bold = True)
			cell.border = all_borders
			cell.alignment = center_alignment

	for row in sheet.iter_rows(min_row = base_row + 2, max_row = base_row + length + 1, min_col = base_column, max_col = base_column + 1):
		for cell in row:
			cell.font, cell.alignment, cell.border = cell_font, center_alignment, all_borders

	for row in sheet.iter_rows(min_row = base_row + 2, max_row = base_row + length + 1, min_col = base_column + 2, max_col = base_column + 4):
		for cell in row:
			cell.font, cell.alignment, cell.border, cell.number_format = cell_font, center_alignment, all_borders, thousands_format

	sheet.column_dimensions[get_column_letter(base_column)].width = 10
	sheet.column_dimensions[get_column_letter(base_column + 1)].width = 12
	sheet.column_dimensions[get_column_letter(base_column + 2)].width = 12
	sheet.column_dimensions[get_column_letter(base_column + 3)].width = 15
	sheet.column_dimensions[get_column_letter(base_column + 4)].width = 15
	
	area_cell_ref = get_column_letter(base_column) + str(base_row + length + 3)

	sheet[area_cell_ref].font = Font(size = 12, bold = True, color = "000000FF")
	sheet[area_cell_ref].alignment = center_alignment


def calculate_area(vertices):
	area = 0
	for i in range(len(vertices) - 1):
		area += vertices[i][0] * vertices[i + 1][1]
		area -= vertices[i][1] * vertices[i + 1][0]

	area += vertices[len(vertices) - 1][0] * vertices[0][1] 	
	area -= vertices[len(vertices) - 1][1] * vertices[0][0]

	area = round(0.5*abs(area), 2)

	return area


def create_tables(workbook, names, parcel_polygons):
	areas = []
	sheet = workbook.active
	sheet.title = "Tabla(s)"
	sheet.merge_cells("B1:F1")
	sheet["B1"] = "Por Agrim Juan A. Núñez"
	sheet["B1"].font = Font(name = "times new roman", size = 12, bold = True, color = "000000FF")
	sheet["B1"].alignment = center_alignment
	base_row = 3
	base_column = 2
	name_index = 0

	for polygon in parcel_polygons:
		sheet.cell(row = base_row - 1, column = base_column, value = f'Para {names[name_index]}:')
		sheet.merge_cells(start_row = base_row - 1, start_column = base_column, end_row = base_row - 1, end_column = base_column + 4)
		sheet.merge_cells(start_row = base_row, start_column = base_column, end_row = base_row, end_column = base_column + 4)
		sheet.cell(row = base_row, column = base_column, value = "Coordenadas UTM Zona 19 Norte")
		sheet.cell(row = base_row + 1, column = base_column, value = 'Est.')
		sheet.cell(row = base_row + 1, column = base_column + 1, value = 'Rumbo')
		sheet.cell(row = base_row + 1, column = base_column + 2, value = 'Dist.(m)')
		sheet.cell(row = base_row + 1, column = base_column + 3, value = 'Este(x)')
		sheet.cell(row = base_row + 1, column = base_column + 4, value = 'Norte(y)')
		length = len(polygon)
		i = 0

		for row in sheet.iter_rows(min_row = base_row + 2, max_row = base_row + length, min_col = base_column, max_col = base_column + 4):
			current_point = (i + 1, polygon[i][0], polygon[i][1])
			next_point = (None, polygon[i + 1][0], polygon[i + 1][1])
			segment = bearing_and_distance(current_point, next_point)
			row[0].value = current_point[0]
			row[1].value = segment[0]
			row[2].value = round(segment[1], 2)
			row[3].value = round(current_point[1], 2)
			row[4].value = round(current_point[2], 2)
			i = i + 1
   
		first_point = (None, polygon[0][0], polygon[0][1])
		last_point = (length, polygon[length - 1][0], polygon[length - 1][1])
		closing_segment = bearing_and_distance(last_point, first_point)
		sheet.cell(row = base_row + length + 1, column = base_column, value = last_point[0])	
		sheet.cell(row = base_row + length + 1, column = base_column + 1, value = closing_segment[0])	
		sheet.cell(row = base_row + length + 1, column = base_column + 2, value = round(closing_segment[1], 2))
		sheet.cell(row = base_row + length + 1, column = base_column + 3, value = round(last_point[1], 2))
		sheet.cell(row = base_row + length + 1, column = base_column + 4, value = round(last_point[2], 2))
		format_table(sheet, base_row, base_column, length)
		current_area = calculate_area(polygon)
		areas.append(current_area)
		area_txt = f'Area = {current_area} m^2' if current_area < 628.86 else f'Area = {current_area} m^2 = {round(current_area/628.86,2)} tareas.'
		sheet.cell(row = base_row + length + 3, column = base_column, value = area_txt)
		sheet.merge_cells(start_row = base_row + length + 3, start_column = base_column, end_row = base_row + length + 3, end_column = base_column + 4)
		base_column += 6
		name_index += 1
  
	if len(parcel_polygons) > 1:
		i = 0
		header_cell = sheet.cell(row = base_row, column = base_column, value = 'Recuadro de Areas')
		sheet.merge_cells(start_row = base_row, end_row = base_row, start_column = base_column, end_column = base_column + 1)
		description_cell = sheet.cell(row = base_row + 1, column = base_column, value = 'Descripción')
		area_cell = sheet.cell(row = base_row + 1, column = base_column + 1, value = 'Area (m^2)')

		for cell in [header_cell, description_cell, area_cell]:
			cell.font = Font(name = "Arial", size = 12, bold = True)
			cell.border = all_borders
			cell.alignment = center_alignment
 
		sheet.cell(row = base_row, column = base_column + 1).border = all_borders
		for row in sheet.iter_rows(min_row = base_row + 2, max_row = base_row + len(areas) + 1, min_col = base_column, max_col = base_column + 1):
			row[0].value = names[i]
			row[0].font = cell_font
			row[0].border = all_borders
			row[0].alignment = center_alignment
			row[1].value = areas[i]
			row[1].font = cell_font
			row[1].border = all_borders
			row[1].alignment = center_alignment
			row[1].number_format = thousands_format
			i += 1

		sheet.column_dimensions[get_column_letter(base_column)].width = max([len(name) for name in names]) + 5
		sheet.column_dimensions[get_column_letter(base_column + 1)].width = 20
		total_label_cell = sheet.cell(row = base_row + len(areas) + 2, column = base_column, value = 'Total')
		total_label_cell.font = Font(name = "Arial", size = 12, bold = True)
		total_label_cell.border = all_borders
		total_label_cell.alignment = center_alignment		
		total = sheet.cell(row = base_row + len(areas) + 2, column = base_column + 1, value = round(sum(areas), 3))
		total.font = Font(name = "Arial", size = 12, bold = True)
		total.border = all_borders
		total.alignment = center_alignment
		total.number_format = thousands_format
