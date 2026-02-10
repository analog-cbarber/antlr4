#!/usr/bin/env python3
"""
Benchmark script for ANTLR Python3 runtime performance.
Measures lexing and parsing performance for baseline comparisons.
"""
import sys
import time
from io import StringIO

# Add src to path
import os
src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src')
sys.path.insert(0, src_path)

from antlr4 import InputStream, CommonTokenStream
from tests.expr.ExprLexer import ExprLexer
from tests.expr.ExprParser import ExprParser


def generate_function(depth: int, name: str = "foo") -> str:
    """Generate a function definition with nested expressions."""
    expr = generate_expression(depth)
    return f"def {name}(x) {{ return {expr}; }}"


def generate_expression(depth: int) -> str:
    """Generate a mathematical expression of given depth."""
    if depth == 0:
        return "x"
    left = generate_expression(depth - 1)
    right = generate_expression(depth - 1)
    return f"({left} + {right})"


def benchmark_lexer(input_text: str, iterations: int = 100) -> tuple[float, int]:
    """Benchmark lexer performance."""
    start = time.perf_counter()
    token_count = 0
    
    for _ in range(iterations):
        input_stream = InputStream(input_text)
        lexer = ExprLexer(input_stream)
        tokens = lexer.getAllTokens()
        token_count = len(tokens)
        
    elapsed = time.perf_counter() - start
    return elapsed, token_count


def benchmark_parser(input_text: str, iterations: int = 100) -> tuple[float, int]:
    """Benchmark parser performance."""
    start = time.perf_counter()
    node_count = 0
    
    for _ in range(iterations):
        input_stream = InputStream(input_text)
        lexer = ExprLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = ExprParser(stream)
        tree = parser.prog()
        # Count nodes in parse tree
        node_count = count_nodes(tree)
        
    elapsed = time.perf_counter() - start
    return elapsed, node_count


def count_nodes(tree) -> int:
    """Recursively count nodes in parse tree."""
    count = 1
    if hasattr(tree, 'getChildCount'):
        for i in range(tree.getChildCount()):
            count += count_nodes(tree.getChild(i))
    return count


def run_benchmarks():
    """Run all benchmarks and display results."""
    print("=" * 70)
    print("ANTLR Python3 Runtime Benchmark - Baseline")
    print("=" * 70)
    print()
    
    # Test cases with different complexity levels
    test_cases = [
        ("Small", "def f(x) { return x + 1; }", 1000),
        ("Medium", generate_function(5), 500),
        ("Large", generate_function(8), 100),
    ]
    
    for name, expression, iterations in test_cases:
        print(f"{name} expression ({len(expression)} chars, {iterations} iterations):")
        print(f"  Expression preview: {expression[:60]}{'...' if len(expression) > 60 else ''}")
        
        # Lexer benchmark
        lex_time, token_count = benchmark_lexer(expression, iterations)
        lex_per_iter = (lex_time / iterations) * 1000  # ms
        tokens_per_sec = (token_count * iterations) / lex_time
        
        print(f"  Lexer:  {lex_time:.3f}s total, {lex_per_iter:.3f}ms/iter")
        print(f"          {token_count} tokens, {tokens_per_sec:,.0f} tokens/sec")
        
        # Parser benchmark
        parse_time, node_count = benchmark_parser(expression, iterations)
        parse_per_iter = (parse_time / iterations) * 1000  # ms
        nodes_per_sec = (node_count * iterations) / parse_time
        
        print(f"  Parser: {parse_time:.3f}s total, {parse_per_iter:.3f}ms/iter")
        print(f"          {node_count} nodes, {nodes_per_sec:,.0f} nodes/sec")
        print()
    
    print("=" * 70)
    print("Benchmark complete")
    print("=" * 70)


if __name__ == "__main__":
    run_benchmarks()
