#
# Copyright (c) 2012-2017 The ANTLR Project. All rights reserved.
# Use of this file is governed by the BSD 3-clause license that
# can be found in the LICENSE.txt file in the project root.
#

from __future__ import annotations


class Chunk(object):
    pass

class TagChunk(Chunk):
    __slots__ = ('tag', 'label')
    tag: str
    label: str | None

    def __init__(self, tag: str, label: str | None = None) -> None:
        self.tag = tag
        self.label = label

    def __str__(self) -> str:
        if self.label is None:
            return self.tag
        else:
            return self.label + ":" + self.tag

class TextChunk(Chunk):
    __slots__ = 'text'
    text: str

    def __init__(self, text: str) -> None:
        self.text = text

    def __str__(self) -> str:
        return "'" + self.text + "'"
