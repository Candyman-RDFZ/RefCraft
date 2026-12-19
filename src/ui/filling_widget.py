'''Filling (first-step) widget for RefCraft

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
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QPushButton

from .doi_table import DOITable

class FillingWidget(QWidget):
	def __init__(self, parent: QWidget):
		super().__init__(parent)
		self.parent_ = parent

		self.layout_ = QVBoxLayout()
		self.setLayout(self.layout_)

		self.title_lbl = QLabel('Filling')
		cur_font= self.title_lbl.font()
		cur_font.setPointSize(self.parent_.width() * 3 // 160)
		self.title_lbl.setFont(cur_font)

		self.frame = QFrame(self)
		self.frame.setFrameShape(QFrame.Shape.Box)
		self.frame_layout = QHBoxLayout(self.frame)

		self.add_btn = QPushButton('Add')
		self.edit_btn = QPushButton('Edit')
		self.del_btn = QPushButton('Delete')

		self.imp_btn = QPushButton('Import')
		self.exp_btn = QPushButton('Export')

		self.doi_table = DOITable(self, self.add_btn, self.edit_btn, self.del_btn, self.imp_btn, self.exp_btn)
		self.doi_table.setFixedHeight(self.parent_.width() * 7 // 20)

		self.frame_layout.addWidget(self.doi_table)

		self.btns_layout = QVBoxLayout()
		self.btns_layout.addWidget(self.add_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addWidget(self.edit_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addWidget(self.del_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addSpacing(self.parent_.width() // 50)

		self.btns_layout.addWidget(self.imp_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addWidget(self.exp_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addStretch()
		self.frame_layout.addLayout(self.btns_layout)

		self.next_btn = QPushButton('Next >')

		self.layout_.addWidget(self.title_lbl, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
		self.layout_.addWidget(self.frame)
		self.layout_.addWidget(self.next_btn, alignment=Qt.AlignmentFlag.AlignRight)