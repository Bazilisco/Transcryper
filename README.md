# 🎙️ Whisper Transcriber Automático

Transcreve vídeos do **YouTube** automaticamente usando **OpenAI Whisper**.  
Feito para ser simples: basta colar a URL e o script faz tudo — download, conversão e transcrição!

---

## ⚙️ Funcionalidades

- 🎧 Download automático do áudio (prioriza `pytube`, usa `yt-dlp` se falhar)
- 🔁 Conversão para WAV com **FFmpeg**
- 🧠 Transcrição via **Whisper (modelo base)**
- 📊 Barra de progresso com `tqdm`
- 💾 Gera arquivo de texto com o mesmo nome do vídeo

---

## 📦 Instalação e uso

1. **Baixe o projeto**
   ```bash
   git clone https://github.com/SEU_USUARIO/whisper-transcriber.git
   cd whisper-transcriber
