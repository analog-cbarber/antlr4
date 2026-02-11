#
# Copyright (c) 2012-2017 The ANTLR Project. All rights reserved.
# Use of this file is governed by the BSD 3-clause license that
# can be found in the LICENSE.txt file in the project root.

# Provides an empty default implementation of {@link ANTLRErrorListener}. The
# default implementation of each method does nothing, but can be overridden as
# necessary.

from __future__ import annotations
from typing import TYPE_CHECKING
import sys

if TYPE_CHECKING:
    from ..Recognizer import Recognizer
    from ..dfa.DFA import DFA
    from ..atn.ATNConfigSet import ATNConfigSet

class ErrorListener(object):

    def syntaxError(self, recognizer: Recognizer, offendingSymbol: object, line: int, column: int, msg: str, e: Exception | None) -> None:
        pass

    def reportAmbiguity(self, recognizer: Recognizer, dfa: DFA, startIndex: int, stopIndex: int, exact: bool, ambigAlts: set, configs: ATNConfigSet) -> None:
        pass

    def reportAttemptingFullContext(self, recognizer: Recognizer, dfa: DFA, startIndex: int, stopIndex: int, conflictingAlts: set, configs: ATNConfigSet) -> None:
        pass

    def reportContextSensitivity(self, recognizer: Recognizer, dfa: DFA, startIndex: int, stopIndex: int, prediction: int, configs: ATNConfigSet) -> None:
        pass

class ConsoleErrorListener(ErrorListener):
    #
    # Provides a default instance of {@link ConsoleErrorListener}.
    #
    INSTANCE: ConsoleErrorListener | None = None

    #
    # {@inheritDoc}
    #
    # <p>
    # This implementation prints messages to {@link System#err} containing the
    # values of {@code line}, {@code charPositionInLine}, and {@code msg} using
    # the following format.</p>
    #
    # <pre>
    # line <em>line</em>:<em>charPositionInLine</em> <em>msg</em>
    # </pre>
    #
    def syntaxError(self, recognizer: Recognizer, offendingSymbol: object, line: int, column: int, msg: str, e: Exception | None) -> None:
        print("line " + str(line) + ":" + str(column) + " " + msg, file=sys.stderr)

ConsoleErrorListener.INSTANCE = ConsoleErrorListener()

class ProxyErrorListener(ErrorListener):

    def __init__(self, delegates: list[ErrorListener]) -> None:
        super().__init__()
        if delegates is None:
            raise ReferenceError("delegates")
        self.delegates: list[ErrorListener] = delegates

    def syntaxError(self, recognizer: Recognizer, offendingSymbol: object, line: int, column: int, msg: str, e: Exception | None) -> None:
        for delegate in self.delegates:
            delegate.syntaxError(recognizer, offendingSymbol, line, column, msg, e)

    def reportAmbiguity(self, recognizer: Recognizer, dfa: DFA, startIndex: int, stopIndex: int, exact: bool, ambigAlts: set, configs: ATNConfigSet) -> None:
        for delegate in self.delegates:
            delegate.reportAmbiguity(recognizer, dfa, startIndex, stopIndex, exact, ambigAlts, configs)

    def reportAttemptingFullContext(self, recognizer: Recognizer, dfa: DFA, startIndex: int, stopIndex: int, conflictingAlts: set, configs: ATNConfigSet) -> None:
        for delegate in self.delegates:
            delegate.reportAttemptingFullContext(recognizer, dfa, startIndex, stopIndex, conflictingAlts, configs)

    def reportContextSensitivity(self, recognizer: Recognizer, dfa: DFA, startIndex: int, stopIndex: int, prediction: int, configs: ATNConfigSet) -> None:
        for delegate in self.delegates:
            delegate.reportContextSensitivity(recognizer, dfa, startIndex, stopIndex, prediction, configs)
