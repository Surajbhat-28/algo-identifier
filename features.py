import re
from typing import List
import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin

# Keywords, types, and stdlib/container tokens to preserve during variable normalization.
PRESERVED_TOKENS = {
    # Python keywords & builtins
    "False", "None", "True", "and", "as", "assert", "async", "await", "break",
    "class", "continue", "def", "del", "elif", "else", "except", "finally",
    "for", "from", "global", "if", "import", "in", "is", "lambda", "nonlocal",
    "not", "or", "pass", "raise", "return", "try", "while", "with", "yield",
    "len", "range", "enumerate", "min", "max", "sorted", "list", "dict", "set",
    "tuple", "int", "float", "bool", "str", "zip", "reversed", "print",
    "append", "pop", "popleft", "extend", "insert", "remove", "index", "count",
    "keys", "values", "items", "get", "add", "collections", "deque", "Queue",
    "SimpleQueue", "math",
    # C++ keywords, types, STL & preprocessor
    "auto", "bool", "break", "case", "char", "class", "const", "continue",
    "default", "do", "double", "else", "enum", "false", "float", "for", "if",
    "inline", "int", "long", "namespace", "new", "nullptr", "NULL", "operator",
    "private", "public", "return", "short", "signed", "sizeof", "static",
    "struct", "switch", "template", "this", "throw", "true", "try", "typedef",
    "typename", "unsigned", "using", "void", "while",
    "std", "vector", "queue", "deque", "stack", "set", "unordered_set", "map",
    "unordered_map", "pair", "string", "size_t", "include", "define", "bits",
    "stdc", "iostream", "algorithm", "utility", "climits", "INT_MAX", "INT_MIN",
    "push", "push_back", "pop_back", "front", "back", "top", "empty", "size",
    "begin", "end", "swap", "iter_swap", "make_pair", "first", "second",
    "find", "emplace", "emplace_back", "reserve", "resize", "clear", "fill",
}

TOKEN_REGEX = re.compile(
    r"""
    <<=|>>=|//=?|\*\*=?|->|::|<=|>=|==|!=|\+\+|--|&&|\|\||<<|>>|\+=|-=|\*=|/=|%=
    |[A-Za-z_]\w*
    |\d+(?:\.\d+)?
    |[+\-*/%<>=!&|^~?:;,.()\[\]{}]
    """,
    re.VERBOSE,
)

CPP_PREPROC_RE = re.compile(
    r"^\s*#\s*(?:include|define|ifdef|ifndef|endif|pragma|if|else|elif|undef)\b"
)


def _detect_language(code: str, language: str = "auto") -> str:
    lang = (language or "auto").strip().lower()
    if lang in ("py", "python"):
        return "python"
    if lang in ("cpp", "c++", "c"):
        return "cpp"
    cpp_signals = (
        "#include" in code
        or "using namespace" in code
        or "std::" in code
        or bool(re.search(r"\b(?:int|void|bool|auto|size_t)\s+\w+\s*\(", code))
        or (";" in code and "{" in code and "}" in code)
    )
    return "cpp" if cpp_signals else "python"


def remove_comments(code: str, language: str = "auto") -> str:
    """Remove comments (and Python docstrings) while preserving C++ preprocessor directives."""
    lang = _detect_language(code, language)
    out: List[str] = []
    i = 0
    n = len(code)

    while i < n:
        ch = code[i]

        # Python triple-quoted strings (often docstrings)
        if lang == "python" and code[i : i + 3] in ('"""', "'''"):
            quote = code[i : i + 3]
            j = code.find(quote, i + 3)
            if j == -1:
                break
            # Replace docstring with newline to keep line structure
            out.append("\n" * code[i : j + 3].count("\n"))
            i = j + 3
            continue

        # String or char literals (preserve as-is during comment stripping)
        if ch in ('"', "'"):
            quote = ch
            out.append(ch)
            i += 1
            while i < n:
                c = code[i]
                out.append(c)
                if c == "\\" and i + 1 < n:
                    out.append(code[i + 1])
                    i += 2
                    continue
                if c == quote:
                    i += 1
                    break
                i += 1
            continue

        # C++ block comment /* ... */
        if code[i : i + 2] == "/*":
            end = code.find("*/", i + 2)
            if end == -1:
                break
            out.append("\n" * code[i : end + 2].count("\n"))
            i = end + 2
            continue

        # C++ line comment // ...
        if code[i : i + 2] == "//":
            end = code.find("\n", i + 2)
            if end == -1:
                break
            i = end
            continue

        # Python # comment (preserve C++ preprocessor lines)
        if ch == "#":
            line_start = code.rfind("\n", 0, i) + 1
            line_end = code.find("\n", i)
            if line_end == -1:
                line_end = n
            line_slice = code[line_start:line_end]
            if lang == "python" or not CPP_PREPROC_RE.match(line_slice):
                i = line_end
                continue

        out.append(ch)
        i += 1

    return "".join(out)


def _strip_strings(code: str) -> str:
    return re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', " STR ", code)


def preprocess_code(code: str, language: str = "auto") -> str:
    """Remove comments, normalize variable/function names to VAR, keep keywords and operators."""
    clean = remove_comments(code, language)
    clean = _strip_strings(clean)
    tokens = TOKEN_REGEX.findall(clean)

    normalized: List[str] = []
    for tok in tokens:
        if tok in PRESERVED_TOKENS:
            normalized.append(tok)
        elif re.fullmatch(r"\d+(?:\.\d+)?", tok):
            normalized.append(tok if tok in {"0", "1", "2"} else "NUM")
        elif re.fullmatch(r"[A-Za-z_]\w*", tok):
            normalized.append("VAR")
        else:
            normalized.append(tok)

    return " ".join(normalized)


def _compute_nested_loop_depth(clean_code: str, lang: str) -> int:
    max_depth = 0
    if lang == "python":
        loop_indents: List[int] = []
        for raw_line in clean_code.splitlines():
            stripped = raw_line.strip()
            if not stripped:
                continue
            indent = len(raw_line.expandtabs(4)) - len(raw_line.expandtabs(4).lstrip(" "))
            while loop_indents and loop_indents[-1] >= indent:
                loop_indents.pop()
            if re.match(r"^(?:async\s+)?(?:for|while)\b", stripped):
                loop_indents.append(indent)
                if len(loop_indents) > max_depth:
                    max_depth = len(loop_indents)
        return max_depth

    # C++ loop nesting via brace depth + single-statement loop tracking
    brace_depth = 0
    brace_loop_depths: List[int] = []
    inline_loop_depths: List[int] = []
    pending_loop = False

    # Remove for-header internals so inner semicolons don't clear inline loops prematurely
    i = 0
    n = len(clean_code)
    while i < n:
        # Match 'for' or 'while' keyword
        if clean_code[i : i + 3] == "for" and (i == 0 or not clean_code[i - 1].isalnum() and clean_code[i - 1] != "_") and (i + 3 == n or not clean_code[i + 3].isalnum() and clean_code[i + 3] != "_"):
            # Skip over (...) header
            j = i + 3
            while j < n and clean_code[j].isspace():
                j += 1
            if j < n and clean_code[j] == "(":
                paren = 1
                j += 1
                while j < n and paren > 0:
                    if clean_code[j] == "(":
                        paren += 1
                    elif clean_code[j] == ")":
                        paren -= 1
                    j += 1
                pending_loop = True
                current_depth = len(brace_loop_depths) + len(inline_loop_depths) + 1
                if current_depth > max_depth:
                    max_depth = current_depth
                i = j
                continue
        elif clean_code[i : i + 5] == "while" and (i == 0 or not clean_code[i - 1].isalnum() and clean_code[i - 1] != "_") and (i + 5 == n or not clean_code[i + 5].isalnum() and clean_code[i + 5] != "_"):
            j = i + 5
            while j < n and clean_code[j].isspace():
                j += 1
            if j < n and clean_code[j] == "(":
                paren = 1
                j += 1
                while j < n and paren > 0:
                    if clean_code[j] == "(":
                        paren += 1
                    elif clean_code[j] == ")":
                        paren -= 1
                    j += 1
                pending_loop = True
                current_depth = len(brace_loop_depths) + len(inline_loop_depths) + 1
                if current_depth > max_depth:
                    max_depth = current_depth
                i = j
                continue

        ch = clean_code[i]
        if ch == "{":
            brace_depth += 1
            if pending_loop:
                brace_loop_depths.append(brace_depth)
                pending_loop = False
        elif ch == "}":
            while brace_loop_depths and brace_loop_depths[-1] >= brace_depth:
                brace_loop_depths.pop()
            brace_depth = max(0, brace_depth - 1)
            while inline_loop_depths and inline_loop_depths[-1] >= brace_depth:
                inline_loop_depths.pop()
        elif ch == ";":
            if pending_loop:
                # e.g. `while (...) ;` or braceless body finished
                pending_loop = False
            while inline_loop_depths and inline_loop_depths[-1] >= brace_depth:
                inline_loop_depths.pop()
        elif not ch.isspace() and pending_loop:
            # Braceless loop body begins
            inline_loop_depths.append(brace_depth)
            pending_loop = False
            continue  # re-process current char (could be another 'for')

        i += 1

    return max_depth


def _detect_recursion(clean_code: str, lang: str) -> int:
    if lang == "python":
        lines = clean_code.splitlines()
        for idx, raw_line in enumerate(lines):
            m = re.match(r"^(\s*)def\s+([A-Za-z_]\w*)\s*\(", raw_line)
            if not m:
                continue
            def_indent = len(m.group(1).expandtabs(4))
            func_name = m.group(2)
            body_lines: List[str] = []
            for next_line in lines[idx + 1 :]:
                stripped = next_line.strip()
                if not stripped:
                    continue
                curr_indent = len(next_line.expandtabs(4)) - len(next_line.expandtabs(4).lstrip(" "))
                if curr_indent <= def_indent:
                    break
                body_lines.append(stripped)
            body = "\n".join(body_lines)
            if re.search(rf"\b{re.escape(func_name)}\s*\(", body):
                return 1
        return 0

    # C++: match function definitions and scan matching braces for self-calls
    sig_re = re.compile(
        r"\b(?:void|int|long|bool|double|float|auto|string|size_t|char|vector\s*<[^>]+>|pair\s*<[^>]+>)\s+([A-Za-z_]\w*)\s*\([^;{}]*\)\s*(?:const\s*)?\{"
    )
    skip_names = {"if", "for", "while", "switch", "main", "catch"}
    for m in sig_re.finditer(clean_code):
        func_name = m.group(1)
        if func_name in skip_names:
            continue
        start = m.end() - 1  # position of '{'
        depth = 0
        end = start
        n = len(clean_code)
        while end < n:
            if clean_code[end] == "{":
                depth += 1
            elif clean_code[end] == "}":
                depth -= 1
                if depth == 0:
                    break
            end += 1
        body = clean_code[start + 1 : end]
        if re.search(rf"\b{re.escape(func_name)}\s*\(", body):
            return 1
    return 0


def _detect_swap(clean_code: str) -> int:
    if re.search(r"\b(?:std::)?(?:iter_)?swap\s*\(", clean_code):
        return 1
    # Python tuple swap: a[i], a[j] = a[j], a[i] or x, y = y, x
    if re.search(r"[^=\n,;]+,\s*[^=\n,;]+\s*=\s*[^=\n,;]+,\s*[^=\n,;]+", clean_code):
        return 1
    # Temp variable swap: t = a; a = b; b = t
    if re.search(
        r"(?:\b(?:int|auto|double|float|long)\s+)?([A-Za-z_]\w*)\s*=\s*([^\n;]+)[;\n]+\s*\2\s*=\s*([^\n;]+)[;\n]+\s*\3\s*=\s*\1\b",
        clean_code,
    ):
        return 1
    return 0


def _detect_mid_calc(clean_code: str) -> int:
    if re.search(r"(//\s*2\b|/\s*2\b|>>\s*1\b)", clean_code):
        return 1
    return 0


def _detect_queue(clean_code: str) -> int:
    if re.search(
        r"(?:\bqueue\s*<|\bdeque\b|\.popleft\s*\(|\.pop\s*\(\s*0\s*\)|\.front\s*\(|\bSimpleQueue\b|\bQueue\b)",
        clean_code,
    ):
        return 1
    return 0


def _detect_stack(clean_code: str) -> int:
    if re.search(r"(?:\bstack\s*<|\.top\s*\(|\.pop_back\s*\()", clean_code):
        return 1
    # Python list used as stack in traversal/iteration: .append(...) + .pop() without popleft/pop(0)
    has_append = bool(re.search(r"\.append\s*\(", clean_code))
    has_empty_pop = bool(re.search(r"\.pop\s*\(\s*\)", clean_code))
    has_queue_pop = bool(re.search(r"\.popleft\s*\(|\.pop\s*\(\s*0\s*\)", clean_code))
    if has_append and has_empty_pop and not has_queue_pop:
        return 1
    return 0


HANDCRAFTED_FEATURE_NAMES = [
    "nested_loop_depth",
    "recursion_present",
    "swap_pattern",
    "mid_calculation",
    "queue_usage",
    "stack_usage",
]


def extract_handcrafted_features(code: str, language: str = "auto") -> List[float]:
    """Extract the 6 structural/algorithmic handcrafted features."""
    lang = _detect_language(code, language)
    clean = _strip_strings(remove_comments(code, lang))

    return [
        float(_compute_nested_loop_depth(clean, lang)),
        float(_detect_recursion(clean, lang)),
        float(_detect_swap(clean)),
        float(_detect_mid_calc(clean)),
        float(_detect_queue(clean)),
        float(_detect_stack(clean)),
    ]


class CodePreprocessor(BaseEstimator, TransformerMixin):
    """Scikit-learn transformer converting raw code strings into normalized token strings."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        results = []
        for item in X:
            if isinstance(item, tuple):
                code, lang = item
            else:
                code, lang = item, "auto"
            results.append(preprocess_code(code, lang))
        return results


class HandcraftedFeatureExtractor(BaseEstimator, TransformerMixin):
    """Scikit-learn transformer extracting handcrafted algorithmic features."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        rows = []
        for item in X:
            if isinstance(item, tuple):
                code, lang = item
            else:
                code, lang = item, "auto"
            rows.append(extract_handcrafted_features(code, lang))
        return np.array(rows, dtype=np.float64)
