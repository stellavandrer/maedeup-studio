# -*- coding: utf-8 -*-
"""Découpe le HTML généré en segments de texte traduisibles et les remplace."""
import re

ATTR = re.compile(r'\b(alt|aria-label|title|placeholder|data-title|content)="([^"]*)"')
ENT = re.compile(r'(&[a-zA-Z#0-9]+;)')
BLOCK = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<title>.*?</title>)', re.S)
LETTER = re.compile(r'[A-Za-zÀ-ÿ]')


def _pieces(text):
    """Un nœud texte entier est un segment (les entités restent dedans)."""
    return [text]


def _swap_text(text, fn):
    out = []
    for part in _pieces(text):
        if not LETTER.search(part):
            out.append(part); continue
        lead = part[:len(part) - len(part.lstrip())]
        trail = part[len(part.rstrip()):]
        new = fn(part.strip())
        if new.startswith('\u2060'):          # marque « collé au mot précédent » (particules coréennes)
            new, lead = new[1:], ''
        out.append(lead + new + trail)
    return ''.join(out)


def walk(html, fn):
    """Applique fn à chaque segment de texte visible et aux attributs traduisibles."""
    res = []
    for chunk in BLOCK.split(html):
        if chunk.startswith('<title>'):
            res.append('<title>' + fn(chunk[7:-8]) + '</title>'); continue
        if chunk.startswith('<script') or chunk.startswith('<style'):
            res.append(chunk); continue
        # attributs
        def attr(m):
            k, v = m.group(1), m.group(2)
            if not LETTER.search(v): return m.group(0)
            return f'{k}="{fn(v.strip())}"'
        # texte entre balises : on traite tag par tag
        parts = re.split(r'(<[^>]+>)', chunk)
        for p in parts:
            if p.startswith('<'):
                res.append(ATTR.sub(attr, p))
            elif p:
                res.append(_swap_text(p, fn))
    return ''.join(res)


def extract(html):
    seen = []
    def fn(s):
        if s not in seen: seen.append(s)
        return s
    walk(html, fn)
    return seen
