from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
codes = 'es ja fr pt it zh pl tr ru'.split()
def read(name): return (root / name).read_text(encoding='utf-8')
def inline(text): return sorted(re.findall(r'\x60([^\x60\n]+)\x60', text))
def fenced_examples(text):
    return re.findall(r'^\x60{3}tonalscript\n(.*?)^\x60{3}$', text, re.M | re.S)
def instructions(text): return text.split('~~~text\n')[1].split('\n~~~')[0]
def example_lines(text):
    return [line for line in instructions(text).splitlines() if line.startswith('<') or line == '# Hillside']
def tags(text): return sorted(re.findall(r'<[^<>\n]*>', instructions(text)))
grammar = read('grammar/GRAMMAR.md')
prompt = read('ai/AI_PROMPT.md')
for code in codes:
    g = read(f'grammar/GRAMMAR.{code}.md')
    p = read(f'ai/AI_PROMPT.{code}.md')
    assert fenced_examples(g) == fenced_examples(grammar), (code, 'grammar examples')
    assert inline(g) == inline(grammar), (code, 'grammar inline notation')
    assert inline(p) == inline(prompt), (code, 'prompt inline notation')
    assert example_lines(p) == example_lines(prompt), (code, 'prompt examples')
    assert tags(p) == tags(prompt), (code, 'prompt tags')
    for source, target, pattern in [(grammar, g, r'^## (\d+)\. '), (prompt, p, r'^=== (\d+)\. ')]:
        assert re.findall(pattern, source, re.M) == re.findall(pattern, target, re.M), (code, 'section numbers')
    for anchor in re.findall(r'\]\(#([^)]*)\)', grammar):
        assert f'](#{anchor})' in g, (code, anchor, 'missing link')
        assert f'<a id="{anchor}"></a>' in g, (code, anchor, 'missing destination')
    assert '(https://creativecommons.org/licenses/by/4.0/)' in g
    assert '(../LICENSE)' in p
    assert f'(../grammar/GRAMMAR.{code}.md)' in p
    for target in (g, p):
        assert not re.search(r'ZX\s*\d+\s*ZX|[\x01\x02]', target, re.I), (code, 'leftover translation marker')
print('18 localized documents preserve notation, examples, links, and sections.')
