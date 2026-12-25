"""Termos com hífen não quebram no hífen ("trade-offs", "pré-condições", "back-end").

sem_quebra_hifen(pagina) recebe o HTML pronto e envolve cada palavra com hífen dos TEXTOS em <span class="sq">
(white-space: nowrap no CSS). O texto não muda (nem o texto-fonte, nem o que se copia ou o que o leitor de tela lê):
só deixa de existir a quebra de linha no hífen. Fica de fora o que é código ou não aceita marcação: <code>, <pre>,
<kbd>, <samp>, <textarea>, <option>, <script>, <style>, <svg>, o <head> inteiro e o que já está em .sem-quebra/.sq.
O jogo faz o mesmo em js/jogo/ui.js (h) e a ementa refaz depois de trocar o idioma em js/site.js.
"""
import re

PALAVRA = re.compile(r"(?<![\w&#-])\w+(?:-\w+)+(?![\w-])")
PULAR = {"code", "pre", "kbd", "samp", "textarea", "option", "script", "style", "svg", "head", "title"}
TAG = re.compile(r"(<!--.*?-->|<[^>]*>)", re.S)
NOME = re.compile(r"<\s*(/?)\s*([a-zA-Z0-9]+)")
VAZIAS = {"br", "img", "input", "meta", "link", "hr", "source", "wbr", "area", "base", "col", "embed", "track"}


def sem_quebra_hifen(pagina):
    pilha = []          # tags abertas que importam: (nome, pula)
    saida = []
    for pedaco in TAG.split(pagina):
        if not pedaco:
            continue
        if pedaco.startswith("<"):
            saida.append(pedaco)
            m = NOME.match(pedaco)
            if not m or pedaco.startswith("<!"):
                continue
            fecha, nome = m.group(1) == "/", m.group(2).lower()
            if nome in VAZIAS or pedaco.endswith("/>"):
                continue
            if fecha:
                for k in range(len(pilha) - 1, -1, -1):
                    if pilha[k][0] == nome:
                        del pilha[k:]
                        break
            else:
                classe = re.search(r'class="([^"]*)"', pedaco)
                ja = classe and ({"sq", "sem-quebra"} & set(classe.group(1).split()))
                pilha.append((nome, nome in PULAR or bool(ja)))
            continue
        if any(p for _, p in pilha):
            saida.append(pedaco)
        else:
            saida.append(PALAVRA.sub(lambda m: f'<span class="sq">{m.group(0)}</span>', pedaco))
    return "".join(saida)
