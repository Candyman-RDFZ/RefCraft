'''Main file for RefCraft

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

from PySide6.QtWidgets import QApplication
import sys

from core.config import SYSTEM, ID
from ui.main_wnd import RefCraftMainWnd

if SYSTEM == 'Windows':
	from ctypes import windll
	windll.shell32.SetCurrentProcessExplicitAppUserModelID(ID)
elif SYSTEM == 'Linux':
	import os
	os.environ['QT_QPA_PLATFORM'] = 'xcb'

app = QApplication([])

refcraft = RefCraftMainWnd()
refcraft.show()

sys.exit(app.exec())