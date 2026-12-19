'''DOI table on the filling widget for RefCraft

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

from PySide6.QtCore import Qt, QStandardPaths
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QWidget, QPushButton, QHeaderView, QAbstractItemView, QDialog, QMessageBox, QFileDialog

from .doi_dialogs import AddEditDialog
from core.settings import load as l, imp, exp

class DOITable(QTableWidget):
	def __init__(self, parent: QWidget, add_btn: QPushButton, edit_btn: QPushButton, del_btn: QPushButton, imp_btn: QPushButton, exp_btn: QPushButton):
		super().__init__(parent)
		self.add_btn = add_btn
		self.edit_btn = edit_btn
		self.del_btn = del_btn
		self.imp_btn = imp_btn
		self.exp_btn = exp_btn

		self.setColumnCount(2)
		self.setHorizontalHeaderLabels(['Reference name', 'DOI number'])
		self.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
		self.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

		self.horizontalHeader().setHighlightSections(False)
		self.verticalHeader().setHighlightSections(False)

		self.setDragEnabled(True)
		self.viewport().setAcceptDrops(True)
		self.setDragDropMode(QAbstractItemView.DragDropMode.InternalMove)
		self.setDragDropOverwriteMode(False)
		self.setDefaultDropAction(Qt.DropAction.MoveAction)

		self.add_btn.clicked.connect(self.add)
		self.edit_btn.clicked.connect(self.edit_)
		self.del_btn.clicked.connect(self.del_)
		self.imp_btn.clicked.connect(self.imp)
		self.exp_btn.clicked.connect(self.exp)
		self.itemSelectionChanged.connect(self.upd_btns)

		self.upd_btns()
	
	def upd_btns(self):
		sel_rows = self.selectionModel().selectedRows()
		self.edit_btn.setEnabled(len(sel_rows) == 1)
		self.del_btn.setEnabled(len(sel_rows))

	def _select_row(self, row: int):
		self.selectRow(row)
		self.setCurrentCell(row, 0)

	def add(self):
		dialog = AddEditDialog(self)
		if dialog.exec() != QDialog.DialogCode.Accepted:
			return
		values = dialog.value()
		rowcnt = self.rowCount()
		self.insertRow(rowcnt)
		for i in range(2):
			item = QTableWidgetItem(values[i])
			item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsDropEnabled)
			self.setItem(rowcnt, i, item)

		self._select_row(rowcnt)

	def edit_(self):
		sel_row = self.selectionModel().selectedRows()
		row = sel_row[0].row()

		dialog = AddEditDialog(self, True, self.item(row, 0).text(), self.item(row, 1).text())
		if dialog.exec() != QDialog.DialogCode.Accepted:
			return
		values = dialog.value()
		for i in range(2):
			item = QTableWidgetItem(values[i])
			item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsDropEnabled)
			self.setItem(row, i, item)
		
		self._select_row(row)

	def del_(self):
		sel_rows = self.selectionModel().selectedRows()
		rows = [row.row() for row in sel_rows]
		rows.sort(reverse=True)
		for row in rows:
			self.removeRow(row)

	def imp(self):
		dialog = QFileDialog(self, 'Import - RefCraft')
		dialog.setOption(QFileDialog.Option.DontUseNativeDialog, True)
		dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptOpen)
		dialog.setNameFilter('Reference list (*.csv)')
		dialog.setDirectory(str(l('save_dir', QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation))))

		if dialog.exec() == QFileDialog.DialogCode.Accepted and dialog.selectedFiles():
			file = dialog.selectedFiles()[0]
			file_data = imp(file)

			if self.rowCount() != 0:
				msgbox = QMessageBox(self)
				msgbox.setWindowTitle('Warning - RefCraft')
				msgbox.setText('There are already references in the table. Importing will overwrite them. Do you wish to continue?')
				msgbox.setIcon(QMessageBox.Icon.Warning)
				yes_btn = msgbox.addButton('Yes', QMessageBox.ButtonRole.AcceptRole)
				no_btn = msgbox.addButton('No', QMessageBox.ButtonRole.RejectRole)
				msgbox.setDefaultButton(no_btn)

				msgbox.exec()
				if msgbox.clickedButton() != yes_btn: return

			self.clearContents()
			cnt = self.rowCount()
			for i in range(cnt):
				self.removeRow(0)
			cnt = 0
			for row in file_data:
				self.insertRow(cnt)
				for i in range(2):
					item = QTableWidgetItem(row[i])
					item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsDropEnabled)
					self.setItem(cnt, i, item)
				cnt += 1

	def exp(self):
		dialog = QFileDialog(self, 'Import - RefCraft')
		dialog.setOption(QFileDialog.Option.DontUseNativeDialog, True)
		dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
		dialog.setNameFilter('Reference list (*.csv)')
		dialog.setDirectory(str(l('save_dir', QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation))))
		dialog.setDefaultSuffix('.csv')

		if dialog.exec() == QFileDialog.DialogCode.Accepted and dialog.selectedFiles():
			file = dialog.selectedFiles()[0]
			data = []
			for i in range(self.rowCount()):
				data.append((self.item(i, 0).text(), self.item(i, 1).text()))
			print(data)
			exp(file, data)