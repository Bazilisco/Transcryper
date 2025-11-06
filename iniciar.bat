@echo off
title Whisper Transcriber
color 0a
echo ==========================================
echo     🚀 WHISPER TRANSCRIBER AUTOMATICO
echo ==========================================

REM --- Verifica se o Python está instalado ---
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Python nao encontrado.
    echo Baixe e instale o Python 3.10+ em: https://www.python.org/downloads/
    pause
    exit /b
)

REM --- Cria o ambiente virtual se não existir ---
if not exist venv (
    echo 🧱 Criando ambiente virtual...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ❌ Erro ao criar o ambiente virtual.
        pause
        exit /b
    )
)

REM --- Ativa o ambiente virtual ---
call venv\Scripts\activate
if %errorlevel% neq 0 (
    echo ❌ Falha ao ativar o ambiente virtual.
    pause
    exit /b
)

REM --- Atualiza o pip ---
echo 🔄 Atualizando instalador (pip)...
python -m pip install --upgrade pip
if %errorlevel% neq 0 (
    echo ⚠️ Falha ao atualizar o pip, continuando...
)

REM --- Instala dependencias principais ---
echo 📦 Instalando dependencias...
pip install --upgrade numpy torch openai-whisper pytube yt-dlp tqdm ffmpeg-python
if %errorlevel% neq 0 (
    echo ❌ Erro ao instalar dependencias!
    pause
    exit /b
)

REM --- Verifica FFmpeg ---
if not exist ffmpeg\bin\ffmpeg.exe (
    echo 🎬 Baixando FFmpeg...
    powershell -Command "Invoke-WebRequest https://www.gyan.dev/ffmpeg/builds/packages/ffmpeg-8.0-essentials_build.zip -OutFile ffmpeg.zip"
    powershell -Command "Expand-Archive ffmpeg.zip -DestinationPath ffmpeg"
    del ffmpeg.zip
    echo ✅ FFmpeg instalado localmente.
) else (
    echo ✅ FFmpeg ja encontrado.
)

REM --- Limpa tela e executa o script principal ---
cls
echo ==========================================
echo       🎙️  INICIANDO TRANSCRICAO
echo ==========================================

python transcrever_youtube.py
if %errorlevel% neq 0 (
    echo ❌ Ocorreu um erro ao executar o script Python.
)

echo.
echo =============================
echo ✅ Finalizado.
echo =============================
pause
