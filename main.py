import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator # <-- Importação corrigida
import random
import time

duration = 5 # segundos de gravação
sample_rate = 44100
points = 0
lista = {
    "inglês": "en",
    "espanhol": "es",
    "russo": "ru",
    "indonésio": "id",
    "polonês": "pl",
    "italiano": "it",
    "turco": "tr",
}

words_by_level = {
    "fácil": ["gato", "cachorro", "maçã", "leite", "sol"],
    "médio": ["casa", "escola", "amigo", "janela", "amarelo"],
    "difícil": ["tecnologia", "universidade", "informação", "pronúncia", "imaginação"]
}

lista_abreviacoes = []

for idioma, abreviacao in lista.items():
    lista_abreviacoes.append(abreviacao)

print("modo jogo: o programa irá falar uma palavra em português e você deve falar a tradução correta para o idioma selecionado.")
#time.sleep(5)
print("modo normal: o programa irá traduzir o que você falar para o idioma selecionado.")
#time.sleep(5)
print("Então, você prefere fazer o modo jogo ou o modo normal? (digite 'jogo' ou 'normal'): ")
#time.sleep(3)
modo = input().lower()

if modo == "jogo":
    duration = 10

if modo == "normal":
    lang = input("Para qual idioma devo traduzir? (para exibir a lista de idiomas e suas abreviações, digite  'lista'): ")

    if lang == "lista":
        print("Lista de idiomas disponíveis:")
        for idioma, abreviacao in lista.items():
            print(f"{idioma}: {abreviacao}")
        lang = input("Digite a abreviação do idioma que devo traduzir: ")
        for lista in lista_abreviacoes:
            if lang == lista:
                break

    for lista in lista_abreviacoes:
        if lang == lista:
            print(f"✅ Você escolheu traduzir para {lang}.")
            break

if modo == "jogo":   
    for a in range(3):
        nivel = input("Selecione o nível de dificuldade (fácil, médio, difícil): ").lower()
        palavra_traduzida = random.choice(words_by_level.get(nivel, []))
        #time.sleep(2)
        print(f"Vamos começar! Fale a palavra que aparecerá no terminal: {palavra_traduzida}")
        print("🎙 Fale agora...")
        
        recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
        sd.wait()
        wav.write("output.wav", sample_rate, recording)
        print("✅ Gravação concluída, estou reconhecendo...")
        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        
        try:
            if modo == "jogo":
                traducao_correta = GoogleTranslator(
                    source='pt',
                    target='en'
                ).translate(palavra_traduzida)
                palavra = recognizer.recognize_google(audio, language="en-US")
            if palavra.lower() == traducao_correta.lower():
                print("✅ Parabéns! Você acertou a tradução.")
                if nivel == "fácil":
                    print("Você ganhou 1 ponto!")
                    points += 1
                elif nivel == "médio":
                    print("Você ganhou 2 pontos!")
                    points += 2
                elif nivel == "difícil":
                    print("Você ganhou 3 pontos!")
                    points += 3
            else:
                print("❌ Ops! A tradução correta era:", traducao_correta)
        
        except sr.UnknownValueError:
            print("😕 A fala não pode ser reconhecida.")
        except sr.RequestError as e:
            print(f"❗ Service error: {e}")
    
    print(f"🏆 Você terminou o jogo com {points} pontos!")

if modo == "normal":
    print("🎙 Fale agora...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("✅ Gravação concluída, estou reconhecendo...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
    
        text = recognizer.recognize_google(audio, language="pt-BR")
        print("📝 Você disse:", text)

        # Tradução usando o deep-translator
        tradutor = GoogleTranslator(source='pt', target=lang)
        texto_traduzido = tradutor.translate(text)
        print("🌍 Tradução para o idioma selecionado:", texto_traduzido)

    except sr.UnknownValueError:
        print("😕 A fala não pode ser reconhecida.")
    except sr.RequestError as e:
        print(f"❗ Service error: {e}")