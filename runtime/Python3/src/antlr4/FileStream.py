#
# Copyright (c) 2012-2017 The ANTLR Project. All rights reserved.
# Use of this file is governed by the BSD 3-clause license that
# can be found in the LICENSE.txt file in the project root.
#

from __future__ import annotations

#
#  This is an InputStream that is loaded from a file all at once
#  when you construct the object.
#

import codecs
from .InputStream import InputStream


class FileStream(InputStream):
    __slots__ = 'fileName'

    fileName: str

    def __init__(self, fileName: str, encoding: str = 'ascii', errors: str = 'strict') -> None:
        super().__init__(self.readDataFrom(fileName, encoding, errors))
        self.fileName = fileName

    def readDataFrom(self, fileName: str, encoding: str, errors: str = 'strict') -> str:
        # read binary to avoid line ending conversion
        with open(fileName, 'rb') as file:
            bytes_data = file.read()
            return codecs.decode(bytes_data, encoding, errors)
