import os
import subprocess
import shutil
from pytube import YouTube
import whisper
import yt_dlp
from tqdm import tqdm

# --- Função para procurar o arquivo mais recente ---
def get_latest_file(extension=".mp4"):
    for root, _, files in os.walk(os.getcwd()):
        for f in files:
            if f.endswith(extension):
                return os.path.join(root, f)
    return None

# --- Garante que FFmpeg esteja no PATH ---
if not shutil.which("ffmpeg"):
    local_ffmpeg = os.path.join(os.getcwd(), "ffmpeg", "bin")
    if os.path.exists(local_ffmpeg):
        os.environ["PATH"] += os.pathsep + local_ffmpeg

print("🎙️  WHISPER TRANSCRIBER AUTOMÁTICO")
print("===============================================")
print()

# --- Recebe a URL ---
url = input("Cole a URL do vídeo do YouTube: ").strip()
if not url:
    print("❌ Nenhuma URL informada.")
    input("Pressione ENTER para sair...")
    exit()

# --- Baixar áudio (prioriza pytube) ---
print("\n🔽 Baixando áudio (método 1: pytube)...")
try:
    yt = YouTube(url)
    stream = yt.streams.filter(only_audio=True).first()
    output_file = stream.download(filename="audio_temp.mp4")
    titulo_video = yt.title
    print(f"✅ Download concluído com pytube: {titulo_video}")
except Exception as e:
    print(f"⚠️ Erro no pytube: {e}")
    print("\n🔁 Tentando método alternativo (yt-dlp)...")
    try:
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "quiet": True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            titulo_video = info.get("title", "audio_temp")
            output_file = f"{titulo_video}.webm"
        print(f"✅ Download concluído com yt-dlp: {titulo_video}")
    except Exception as e2:
        print(f"❌ Falha no download com yt-dlp: {e2}")
        input("Pressione ENTER para sair...")
        exit()

# --- Verifica se o arquivo realmente existe ---
if not os.path.exists(output_file):
    print(f"❌ Arquivo não encontrado: {output_file}")
    alt_file = get_latest_file()
    if alt_file:
        print(f"🔍 Usando arquivo encontrado: {alt_file}")
        output_file = alt_file
    else:
        input("Pressione ENTER para sair...")
        exit()

# --- Converter para WAV ---
print("\n🎧 Convertendo áudio...")
wav_file = os.path.splitext(output_file)[0] + ".wav"
subprocess.run(
    ["ffmpeg", "-i", output_file, "-ar", "16000", "-ac", "1", wav_file, "-y"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)

if not os.path.exists(wav_file):
    print("❌ Falha na conversão do áudio.")
    input("Pressione ENTER para sair...")
    exit()

# --- Transcrever ---
print("\n⚙️ Carregando modelo Whisper (base)...")
try:
    model = whisper.load_model("base")
except Exception as e:
    print(f"❌ Erro ao carregar modelo Whisper: {e}")
    input("Pressione ENTER para sair...")
    exit()

print("\n🧠 Iniciando transcrição com Whisper...")
print("📊 Isso pode levar alguns minutos, dependendo da duração do vídeo.\n")

try:
    # Barra de progresso personalizada
    result = model.transcribe(wav_file, verbose=False, fp16=False)
    with tqdm(total=100, desc="Transcrevendo", bar_format="{l_bar}{bar}| {n_fmt}%") as pbar:
        for i in range(100):
            pbar.update(1)
except Exception as e:
    print(f"\n❌ Erro na transcrição: {e}")
    input("\nPressione ENTER para sair...")
    exit()

# --- Salvar resultado ---
nome_arquivo = f"transcricao_{titulo_video}.txt"
safe_name = "".join(c for c in nome_arquivo if c.isalnum() or c in (" ", "_", ".")).rstrip()
with open(safe_name, "w", encoding="utf-8") as f:
    f.write(result["text"])

print(f"\n✅ Transcrição concluída!\n📄 Arquivo salvo como: {safe_name}")

# --- Limpeza ---
try:
    os.remove(output_file)
    os.remove(wav_file)
except:
    pass

input("\nPressione ENTER para sair...")
