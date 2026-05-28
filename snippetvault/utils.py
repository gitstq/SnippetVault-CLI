"""
Utility functions for SnippetVault
"""
import re
from typing import List, Optional
from datetime import datetime


# Language detection patterns
LANGUAGE_PATTERNS = {
    'python': [
        r'^\s*(def|class|import|from|if __name__|print\(|#.*python)',
        r'\.py$'
    ],
    'javascript': [
        r'\b(const|let|var|function|=>|document\.|window\.|console\.log)',
        r'\.js$'
    ],
    'typescript': [
        r'\b(interface|type\s+\w+|:\s*(string|number|boolean)\b)',
        r'\.ts$'
    ],
    'rust': [
        r'\b(fn|let\s+mut|impl|struct|enum|match|use\s+\w+::)',
        r'\.rs$'
    ],
    'go': [
        r'\b(package|func|import\s+\(|go\s+|chan\s|defer\s)',
        r'\.go$'
    ],
    'java': [
        r'\b(public\s+class|private|protected|System\.out|import\s+java)',
        r'\.java$'
    ],
    'cpp': [
        r'\b(#include|std::|cout\s*<<|int\s+main\s*\(|class.*\{)',
        r'\.(cpp|cc|hpp)$'
    ],
    'c': [
        r'\b(#include|printf\s*\(|scanf\s*\(|int\s+main\s*\()',
        r'\.(c|h)$'
    ],
    'bash': [
        r'^\s*#!/bin/bash',
        r'\b(echo|if\s+\[|then|fi|for\s+\w+\s+in)'
    ],
    'sql': [
        r'\b(SELECT|INSERT|UPDATE|DELETE|FROM|WHERE|JOIN|CREATE\s+TABLE)',
        r'\.sql$'
    ],
    'html': [
        r'<(!DOCTYPE|html|div|span|p|a|img)',
        r'\.html?$'
    ],
    'css': [
        r'[.#]\w+\s*\{',
        r'\b(margin|padding|display|color|background)',
        r'\.css$'
    ],
    'json': [
        r'^\s*[\{\[]',
        r'"\w+":\s*"',
        r'\.json$'
    ],
    'yaml': [
        r'^\s*\w+:\s*\w+',
        r'\.ya?ml$'
    ],
    'dockerfile': [
        r'^\s*(FROM|RUN|CMD|EXPOSE|ENV|COPY|ADD|ENTRYPOINT)',
        r'Dockerfile'
    ],
    'markdown': [
        r'^\s*(#{1,6}\s|```|\[.*?\]\(.*?\)|\*\*|__)',
        r'\.md$'
    ],
    'regex': [
        r'^[\^\$\.\*\+\?\[\]\(\)\\\|\{\}]+.*$'
    ]
}


def detect_language(code: str, filename: str = '') -> str:
    """
    Detect programming language from code content and optional filename
    """
    if not code:
        return 'text'
    
    # Check filename first if provided
    if filename:
        for lang, patterns in LANGUAGE_PATTERNS.items():
            for pattern in patterns:
                if pattern.startswith(r'\.'):  # It's a file extension pattern
                    if re.search(pattern, filename, re.IGNORECASE):
                        return lang
    
    # Check code content
    scores = {}
    for lang, patterns in LANGUAGE_PATTERNS.items():
        score = 0
        for pattern in patterns:
            if not pattern.startswith(r'\.'):  # Skip extension patterns
                matches = len(re.findall(pattern, code, re.MULTILINE | re.IGNORECASE))
                score += matches
        if score > 0:
            scores[lang] = score
    
    if scores:
        return max(scores, key=scores.get)
    
    return 'text'


def suggest_tags(code: str, language: str) -> List[str]:
    """
    Suggest tags based on code content
    """
    tags = [language] if language != 'text' else []
    
    # Common patterns to detect
    patterns = {
        'function': r'\b(def|function|fn|func)\s+\w+',
        'class': r'\b(class|struct|impl)\s+\w+',
        'loop': r'\b(for|while|loop)\s+',
        'conditional': r'\b(if|else|switch|match)\b',
        'api': r'\b(http|api|request|response|fetch|axios|requests)\b',
        'database': r'\b(database|db|sql|query|select|insert|mongo|redis)\b',
        'async': r'\b(async|await|promise|callback|Future)\b',
        'test': r'\b(test|spec|describe|it\(|assert|expect)\b',
        'cli': r'\b(argparse|click|typer|command|argv)\b',
        'web': r'\b(html|css|dom|router|component|app|server)\b',
        'file': r'\b(open|read|write|file|path|io|fs)\b',
        'network': r'\b(socket|tcp|udp|http|url|network|client|server)\b',
        'security': r'\b(auth|token|jwt|password|encrypt|hash|security)\b',
        'config': r'\b(config|setting|env|yaml|json|toml)\b',
        'logging': r'\b(log|logger|print|debug|info|error|warn)\b',
        'math': r'\b(math|random|sqrt|sin|cos|tan|pi|e\b)',
        'date': r'\b(date|time|datetime|timestamp|now|today)\b',
        'json': r'\b(json|loads|dumps|parse|stringify)\b',
        'regex': r'\b(regex|match|search|findall|pattern)\b',
        'exception': r'\b(try|except|catch|throw|error|Exception)\b',
    }
    
    code_lower = code.lower()
    
    for tag, pattern in patterns.items():
        if re.search(pattern, code, re.IGNORECASE):
            if tag not in tags:
                tags.append(tag)
    
    return tags[:5]  # Limit to 5 tags


def format_timestamp(timestamp: str) -> str:
    """
    Format timestamp for display
    """
    try:
        # Try parsing ISO format
        dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        return dt.strftime('%Y-%m-%d')
    except:
        try:
            # Try parsing common formats
            for fmt in ['%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M:%S.%f']:
                try:
                    dt = datetime.strptime(timestamp, fmt)
                    return dt.strftime('%Y-%m-%d')
                except:
                    continue
        except:
            pass
    
    # Return original if parsing fails
    return timestamp[:10] if len(timestamp) > 10 else timestamp


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Truncate text to max length with ellipsis
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + '...'


def highlight_matches(text: str, query: str) -> str:
    """
    Highlight query matches in text (for terminal output)
    """
    if not query:
        return text
    
    # Simple case-insensitive highlighting
    pattern = re.compile(re.escape(query), re.IGNORECASE)
    return pattern.sub(f'[bold red]{query}[/bold red]', text)


def validate_snippet_data(title: str, code: str) -> tuple[bool, Optional[str]]:
    """
    Validate snippet data before saving
    """
    if not title or not title.strip():
        return False, "Title is required"
    
    if len(title) > 200:
        return False, "Title is too long (max 200 characters)"
    
    if not code or not code.strip():
        return False, "Code content is required"
    
    if len(code) > 100000:
        return False, "Code is too long (max 100KB)"
    
    return True, None


def generate_snippet_id() -> str:
    """
    Generate a unique snippet ID
    """
    import uuid
    return str(uuid.uuid4())[:8]


def estimate_lines_of_code(code: str) -> int:
    """
    Estimate lines of code (excluding empty lines and comments)
    """
    lines = code.split('\n')
    loc = 0
    
    for line in lines:
        stripped = line.strip()
        # Skip empty lines
        if not stripped:
            continue
        # Skip comment lines (basic detection)
        if stripped.startswith('#') or stripped.startswith('//') or stripped.startswith('/*'):
            continue
        loc += 1
    
    return loc


def get_file_extension(language: str) -> str:
    """
    Get common file extension for a language
    """
    extensions = {
        'python': '.py',
        'javascript': '.js',
        'typescript': '.ts',
        'rust': '.rs',
        'go': '.go',
        'java': '.java',
        'cpp': '.cpp',
        'c': '.c',
        'bash': '.sh',
        'sql': '.sql',
        'html': '.html',
        'css': '.css',
        'json': '.json',
        'yaml': '.yaml',
        'markdown': '.md',
        'dockerfile': '',
        'regex': '.txt',
    }
    
    return extensions.get(language.lower(), '.txt')
