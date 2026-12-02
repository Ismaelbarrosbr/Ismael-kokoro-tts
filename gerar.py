"""Gera narração em PT-BR a partir de um roteiro .txt.

Cada parágrafo (separado por linha em branco) vira um áudio separado,
pronto para encaixar como cena no CapCut.

Uso:
    python gerar.py roteiros/exemplo.txt               # Antonio (padrão)
    python gerar.py roteiros/exemplo.txt --voz thalita
    python gerar.py roteiros/exemplo.txt --voz ambas   # gera com as duas
    python gerar.py roteiros/exemplo.txt --velocidade +10%
"""
import argparse
import asyncio
from pathlib import Path

import edge_tts

VOZES = {
    "antonio": "pt-BR-AntonioNeural",
    "thalita": "pt-BR-ThalitaMultilingualNeural",
}


def ler_cenas(arquivo: Path) -> list[str]:
    texto = arquivo.read_text(encoding="utf-8")
    blocos = [b.strip() for b in texto.split("\n\n")]
    return [" ".join(b.split()) for b in blocos if b]


async def narrar(texto: str, voz: str, destino: Path, velocidade: str, tom: str):
    comunicar = edge_tts.Communicate(texto, voz, rate=velocidade, pitch=tom)
    await comunicar.save(str(destino))


async def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("roteiro", type=Path)
    p.add_argument("--voz", default="antonio", choices=[*VOZES, "ambas"])
    p.add_argument("--velocidade", default="+0%", help="ex.: -10%%, +15%%")
    p.add_argument("--tom", default="+0Hz", help="ex.: -5Hz, +5Hz")
    p.add_argument("--saida", type=Path, default=Path("saida"))
    a = p.parse_args()

    cenas = ler_cenas(a.roteiro)
    vozes = list(VOZES) if a.voz == "ambas" else [a.voz]
    pasta = a.saida / a.roteiro.stem
    pasta.mkdir(parents=True, exist_ok=True)

    for nome in vozes:
        for i, cena in enumerate(cenas, 1):
            destino = pasta / f"{nome}_cena{i:02d}.mp3"
            await narrar(cena, VOZES[nome], destino, a.velocidade, a.tom)
            print(f"ok  {destino}")
        completo = pasta / f"{nome}_completo.mp3"
        await narrar(" ".join(cenas), VOZES[nome], completo, a.velocidade, a.tom)
        print(f"ok  {completo}")


if __name__ == "__main__":
    asyncio.run(main())
