# Narração PT-BR (Antonio e Thalita)

Gera locução para vídeos de lançamento imobiliário com as vozes neurais da Microsoft:

| Nome no script | Voz | Perfil |
|---|---|---|
| `antonio` (padrão) | pt-BR-AntonioNeural | masculina |
| `thalita` | pt-BR-ThalitaMultilingualNeural | feminina |

Precisa de internet. Cada parágrafo do roteiro vira um MP3 separado (uma cena),
além de um arquivo com a narração completa.

## Instalação (Windows, uma vez só)

```powershell
cd C:\Users\Usuario\Videos
git clone https://github.com/Ismaelbarrosbr/Ismael-kokoro-tts.git
cd Ismael-kokoro-tts
uv venv
uv pip install -r requirements.txt
```

## Uso

1. Escreva o roteiro em `roteiros\meu-video.txt`, deixando uma linha em branco entre as cenas.
2. Rode:

```powershell
uv run gerar.py roteiros\meu-video.txt                    # Antonio
uv run gerar.py roteiros\meu-video.txt --voz thalita      # Thalita
uv run gerar.py roteiros\meu-video.txt --voz ambas        # as duas, para comparar
uv run gerar.py roteiros\meu-video.txt --velocidade +10%  # mais rápido
```

3. Os áudios saem em `saida\meu-video\` (`antonio_cena01.mp3`, `antonio_completo.mp3`…).
   Arraste para o CapCut, uma cena por clipe.

## Atualizar

```powershell
git pull
```

## Backup do Kokoro (offline)

A pasta `kokoro/` guarda uma cópia do modelo para uso sem internet:

- `kokoro-v1.0.int8.onnx` (~92 MB): versão compacta do modelo. O original de ~310 MB
  passa do limite de 100 MB do GitHub, mas continua disponível na página oficial:
  https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
- `voices-v1.0.bin` (~28 MB): todas as vozes, incluindo `pf_dora`, `pm_alex` e `pm_santa`.

Para usar com o `kokoro-onnx`:

```python
from kokoro_onnx import Kokoro
kokoro = Kokoro("kokoro/kokoro-v1.0.int8.onnx", "kokoro/voices-v1.0.bin")
audio, sr = kokoro.create("Texto aqui", voice="pm_alex", speed=1.0, lang="pt-br")
```
