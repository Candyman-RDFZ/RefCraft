'''DOI fetching engine for RefCraft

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

from PySide6.QtCore import QObject, Signal, QUrl
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkRequest, QNetworkReply
from PySide6.QtWidgets import QWidget

import json

class DOIFetcher(QObject):
    started = Signal(int) # idx
    succeeded = Signal(int, dict) # idx, metadata
    failed = Signal(int, int) # idx, errcode

    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.manager = QNetworkAccessManager(self)
        self.queue = []
        self.active = 0
        self.max_fetch = 5