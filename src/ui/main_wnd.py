'''Main window for RefCraft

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
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QStackedWidget, QLabel, QFrame, QPushButton

from core.utils import get_wnd_size as g
from .filling_widget import FillingWidget
from .fetching_widget import FetchingWidget

class RefCraftMainWnd(QMainWindow):
	def __init__(self):
		super().__init__()

		self.setWindowTitle('RefCraft')
		self.setFixedSize(g())

		self.main_widget = QWidget()
		self.main_layout = QVBoxLayout()
		self.main_widget.setLayout(self.main_layout)

		self.title_label = QLabel('RefCraft', self)
		self.title_label.setFont(QFont('Consolas', self.width() * 3 // 100))
		self.main_layout.addWidget(self.title_label, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
		
		self.sep1 = QFrame(self)
		self.sep1.setFrameShape(QFrame.Shape.HLine)
		self.main_layout.addWidget(self.sep1, alignment=Qt.AlignmentFlag.AlignTop)

		self.stk_widget = QStackedWidget()

		self.filling_widget = FillingWidget(self)
		self.stk_widget.insertWidget(0, self.filling_widget)

		self.fetching_widget = FetchingWidget(self)
		self.stk_widget.insertWidget(1, self.fetching_widget)

		self.stk_widget.setCurrentIndex(0)
		self.main_layout.addWidget(self.stk_widget, alignment=Qt.AlignmentFlag.AlignCenter)

		self.sep2 = QFrame(self)
		self.sep2.setFrameShape(QFrame.Shape.HLine)
		self.main_layout.addWidget(self.sep2, alignment=Qt.AlignmentFlag.AlignBottom)

		self.misc_btn = QHBoxLayout()
		self.misc_btn.addStretch()

		self.settings_btn = QPushButton('Settings')
		self.misc_btn.addWidget(self.settings_btn)
		
		self.about_btn = QPushButton('About')
		self.misc_btn.addWidget(self.about_btn)
		self.misc_btn.addStretch()
		
		self.main_layout.addLayout(self.misc_btn)

		self.misc_label = QLabel('RefCraft version 0.0pre')
		self.main_layout.addWidget(self.misc_label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignBottom)

		self.setCentralWidget(self.main_widget)