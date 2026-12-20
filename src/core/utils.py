'''Misc utilities for RefCraft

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

from PySide6.QtCore import QSize
from PySide6.QtGui import  QGuiApplication

def get_wnd_size() -> QSize:
	screen = QGuiApplication.primaryScreen()
	width = screen.size().width() * 2 // 5
	height = width * 7 // 10
	return QSize(width, height)

def get_color(color: str) -> str:
	if color == 'red':
		return '#FF7F7F'