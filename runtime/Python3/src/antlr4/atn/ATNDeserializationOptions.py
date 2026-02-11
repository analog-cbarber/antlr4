# Copyright (c) 2012-2017 The ANTLR Project. All rights reserved.
# Use of this file is governed by the BSD 3-clause license that
# can be found in the LICENSE.txt file in the project root.

from __future__ import annotations
from typing import Any

# need a forward declaration
ATNDeserializationOptions = None

class ATNDeserializationOptions(object):
    __slots__ = ('readonly', 'verifyATN', 'generateRuleBypassTransitions')
    readonly: bool
    verifyATN: bool
    generateRuleBypassTransitions: bool

    defaultOptions: ATNDeserializationOptions | None = None

    def __init__(self, copyFrom: ATNDeserializationOptions | None = None) -> None:
        self.readonly = False
        self.verifyATN = True if copyFrom is None else copyFrom.verifyATN
        self.generateRuleBypassTransitions = False if copyFrom is None else copyFrom.generateRuleBypassTransitions

    def __setattr__(self, key: str, value: Any) -> None:
        if key!="readonly" and self.readonly:
            raise Exception("The object is read only.")
        super(type(self), self).__setattr__(key,value)

ATNDeserializationOptions.defaultOptions = ATNDeserializationOptions()
ATNDeserializationOptions.defaultOptions.readonly = True
