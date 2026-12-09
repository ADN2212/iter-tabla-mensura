from io import open
from tkinter import messagebox
import re

def extract_coords_from_pm(path):
	with open(path, encoding = 'utf-8') as f:
		lines = f.readlines()
		coords = []

		while lines[len(lines) - 1] == '\n':
			lines.pop()

		if not lines[0] == "AutoCAD-MIM por FeloCAD\n":
			messagebox.showwarning('Error', f'El archivo ingresado no cumple con el formato.\nRevise: {path}.')
			return False

		for i in range(1, len(lines)):
			try:
				easting, northing = lines[i].split()
				coords.append((round(float(easting), 3),  round(float(northing), 3)))
			except ValueError:
				messagebox.showwarning('Error', f'Hay un error en la line No.{"0" + str(i) if i < 10 else i}, verifique que esta no haya sido alterada.\nRevise: {path}')
				return False

		while coords[0][0] == coords[len(coords) - 1][0] and coords[0][1] == coords[len(coords) - 1][1]:
			coords.pop()

		return coords


def extract_coords_from_list(path):
	with open(path, encoding = 'utf-8') as f:
		lines = f.readlines()
		coords = []
		while lines[len(lines) - 1] == '\n':
			lines.pop()

		for i in range(len(lines)):
			line = lines[i]
			if "X" in line and "Y" in line and "Z" in line:
				pos_x = re.search("X", line).span()[0]
				pos_y = re.search("Y", line).span()[0]
				pos_z = re.search("Z", line).span()[0]
				easting = ""
				northing = ""
    
				for j in range(pos_x, pos_y):
					if line[j].isdigit() or line[j] == ".":
						easting += line[j]

				for k in range(pos_y, pos_z):
					if line[k].isdigit() or line[k] == ".":
						northing += line[k]	

				try:
					easting = round(float(easting), 3)
					northing = round(float(northing), 3)
					coords.append((easting, northing))

				except ValueError:
					messagebox.showwarning('Error', f'La line No {"0" + str(i + 1) if i < 10 else i + 1} no cumple con el formato.\nRevise: {path}')	
					return False
				
			else:
				messagebox.showwarning('Error', f'La line No {"0" + str(i + 1) if i < 10 else i + 1} no cumple con el formato.\nRevise: {path}')	
				print(line)
				return False

		while coords[0][0] == coords[len(coords) - 1][0] and coords[0][1] == coords[len(coords) - 1][1]:
			coords.pop()

		return coords
