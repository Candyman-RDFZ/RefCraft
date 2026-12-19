from PySide6.QtWidgets import QDialog, QDialogButtonBox, QWidget, QVBoxLayout, QFormLayout, QLineEdit

class AddEditDialog(QDialog):
	def __init__(self, parent: QWidget, edit: bool = False, ref_name: str = '', doi_num: str = ''):
		super().__init__(parent)
		self.setWindowTitle('Add reference')
		if edit:
			self.setWindowTitle('Edit reference')
		
		self.layout_ = QVBoxLayout()
		self.setLayout(self.layout_)

		self.form = QFormLayout()

		self.ref_edit = QLineEdit()
		self.form.addRow('Reference name: ', self.ref_edit)
		self.doi_edit = QLineEdit()
		self.form.addRow('DOI number: ', self.doi_edit)
		self.layout_.addLayout(self.form)

		if edit:
			self.ref_edit.setText(ref_name)
			self.doi_edit.setText(doi_num)

		self.btn_box = QDialogButtonBox()
		self.ok_btn = self.btn_box.addButton('OK', QDialogButtonBox.ButtonRole.AcceptRole)
		self.cancel_btn = self.btn_box.addButton('Cancel', QDialogButtonBox.ButtonRole.RejectRole)

		self.btn_box.accepted.connect(self.accept)
		self.btn_box.rejected.connect(self.reject)
		self.layout_.addWidget(self.btn_box)
		
		self.layout_.setSizeConstraint(QVBoxLayout.SizeConstraint.SetFixedSize)
	
	def value(self) -> tuple:
		return (self.ref_edit.text(), self.doi_edit.text())