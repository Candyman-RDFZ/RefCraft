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
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame, QPushButton, QMessageBox

from .doi_table import DOITable
from core.doi_utils import valid_doi, clean_doi
from core.settings import load as l

from collections import Counter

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

		self.info_lbl = QLabel('Fill in your references using the buttons below. Drag and drop to alter the order.')

		self.add_btn = QPushButton('Add')
		self.edit_btn = QPushButton('Edit')
		self.del_btn = QPushButton('Delete')

		self.imp_btn = QPushButton('Import')
		self.exp_btn = QPushButton('Export')

		self.doi_table = DOITable(self, self.add_btn, self.edit_btn, self.del_btn, self.imp_btn, self.exp_btn)
		self.doi_table.setFixedHeight(self.parent_.width() * 3 // 10)
		self.doi_table.set_data(l('last_refs', []))

		self.frame_layout.addWidget(self.doi_table)

		self.btns_layout = QVBoxLayout()
		self.btns_layout.addWidget(self.add_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addWidget(self.edit_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addWidget(self.del_btn, alignment=Qt.AlignmentFlag.AlignTop)
		self.btns_layout.addStretch()

		self.btns_layout.addWidget(self.imp_btn, alignment=Qt.AlignmentFlag.AlignBottom)
		self.btns_layout.addWidget(self.exp_btn, alignment=Qt.AlignmentFlag.AlignBottom)
		self.frame_layout.addLayout(self.btns_layout)

		self.next_btn = QPushButton('Next >')
		self.next_btn.clicked.connect(self.validate)

		self.layout_.addWidget(self.title_lbl, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
		self.layout_.addWidget(self.info_lbl, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
		self.layout_.addWidget(self.frame)
		self.layout_.addWidget(self.next_btn, alignment=Qt.AlignmentFlag.AlignRight)

	def validate(self):
		data = self.doi_table.get_value()

		if not data:
			msgbox = QMessageBox(self)
			msgbox.setWindowTitle('Error - RefCraft')
			msgbox.setText('Please fill in your references.')
			msgbox.setIcon(QMessageBox.Icon.Critical)
			ok_btn = msgbox.addButton('OK', QMessageBox.ButtonRole.AcceptRole)
			msgbox.exec()
			return

		ref_names = [row[0] for row in data]
		doi_nums = [clean_doi(row[1]) for row in data]

		invalid_dois = [i for i, doi in enumerate(doi_nums) if not valid_doi(doi)]
		if invalid_dois:
			msgbox = QMessageBox(self)
			msgbox.setWindowTitle('Error - RefCraft')
			msgbox.setText(f'There are {len(invalid_dois)} invalid reference(s). Please correct them to continue. These references will be highlighted in red.')
			msgbox.setIcon(QMessageBox.Icon.Critical)
			ok_btn = msgbox.addButton('OK', QMessageBox.ButtonRole.AcceptRole)
			msgbox.exec()
			self.doi_table.hightlight_rows(invalid_dois, 'red')
			return

		counts = Counter(ref_names)
		dup_indices = [i for i, name in enumerate(ref_names) if counts[name] > 1]
		if dup_indices:
			msgbox = QMessageBox(self)
			msgbox.setWindowTitle('Error - RefCraft')
			msgbox.setText(f'There are {len(dup_indices)} duplicating reference(s). Please correct them to continue. These references will be highlighted in red.')
			msgbox.setIcon(QMessageBox.Icon.Critical)
			ok_btn = msgbox.addButton('OK', QMessageBox.ButtonRole.AcceptRole)
			msgbox.exec()
			self.doi_table.hightlight_rows(dup_indices, 'red')
			return

		self.parent_.stk_widget.setCurrentIndex(1)
		self.parent_.fetching_widget.start_fetch(data)