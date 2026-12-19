'''Settings handling file for RefCraft

Copyright (C) 2026 Candy_man.

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
'''

from PySide6.QtCore import QSettings

from core.config import ORG, NAME
import csv

settings = QSettings(ORG, NAME)

def save(key: str, value):
	global settings
	settings.setValue(key, value)

def load(key: str, default):
	global settings
	if not settings.contains(key):
		save(key, default)
		return default
	return settings.value(key)

def imp(filename: str) -> list:
	with open(filename, 'r', encoding='utf-8', newline='') as file:
		reader = csv.reader(file)
		res = []
		for row in reader:
			lr = len(row)
			ref_name = row[0] if lr > 0 else ''
			doi_num = row[1] if lr > 1 else ''
			res.append((ref_name, doi_num))
		return res
	
def exp(filename: str, data: list):
	with open(filename, 'w', encoding='utf-8', newline='') as file:
		writer = csv.writer(file)
		for row in data:
			writer.writerow(row)