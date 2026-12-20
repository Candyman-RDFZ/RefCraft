'''Fetching (second-step) widget for RefCraft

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

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget

class FetchingWidget(QWidget):
    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.parent_ = parent

    def start_fetch(self, data: list):
        self.data = data