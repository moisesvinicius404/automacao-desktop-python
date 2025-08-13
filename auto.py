
import pyautogui as pa
import time

# Pausa padrão entre comandos
pa.PAUSE = 0.6

# 1 - Abrir o navegador
pa.press('win')
pa.write('Microsoft Edge')
pa.press('Enter')

# 2 - Aguardar e abrir o login do Instagram
time.sleep(9)
pa.click(x=377, y=52)  # Barra de endereços
pa.write('https://www.instagram.com/')
pa.press('enter')

# 3 - Fazer login no Instagram
usuario = "usuarios"
senha = "12345678"

time.sleep(20)
pa.click(x=828, y=271)  # Campo de usuário
pa.hotkey('ctrl', 'a')
pa.press('backspace')
time.sleep(2)
pa.write(usuario)
pa.press('tab')
pa.write(senha)
pa.click(x=874, y=364)  # Botão de login

time.sleep(9)
pa.click(x=784, y=439)  # Não salvar informações
time.sleep(10)
pa.click(x=87, y=422)   # Abrir mensagens
time.sleep(8)

# 4 - Loop de envio de mensagens
pa.click(x=229, y=436)  # Campo de texto
pa.PAUSE = 0.7

while True:
    mensagens = [
        "Olá!",
        "Oi! Queria dizer que você é uma pessoa especial. Não desista dos seus sonhos e objetivos.",
        "Às vezes tudo pode parecer difícil, mas o que seria da vida sem desafios?",
        "Um dia você vai olhar para trás e ver que valeu a pena não ter desistido. Vai pensar: 'Parabéns para mim!'",
        "Assista um bom filme, saia para caminhar no final da tarde, aprecie o céu e a natureza.",
        "Às vezes achamos que o mundo está sem graça, mas é porque não olhamos para o que há de precioso ao nosso redor.",
        "A vida foi feita para ser vivida. Não se apegue apenas a bens materiais, pois tudo passa.",
        "Acredite em você! Todos podem deixar de acreditar, mas você precisa confiar em si mesmo.",
        "Processando..."
    ]
    
    for msg in mensagens:
        pa.write(msg)
        pa.press('enter')
    
    time.sleep(6)
