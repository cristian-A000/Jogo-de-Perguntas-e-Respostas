import flet as ft
import random

perguntas_do_milhao = [
    {
        "pergunta": "Qual é a capital do Brasil?",
        "opcoes": ["São Paulo", "Brasília", "Rio de Janeiro", "Belo Horizonte"],
        "resposta_correta": "Brasília",
        "dificuldade": "facil"
    },
    {
        "pergunta": "Quantos dias tem um ano bissexto?",
        "opcoes": ["364", "365", "366", "367"],
        "resposta_correta": "366",
        "dificuldade": "facil"
    },
    {
        "pergunta": "Qual desses animais é um mamífero?",
        "opcoes": ["Sapo", "Golfinho", "Galo", "Jacaré"],
        "resposta_correta": "Golfinho",
        "dificuldade": "facil"
    },
    {
        "pergunta": "Em que continente está localizado o Japão?",
        "opcoes": ["Europa", "África", "Ásia", "Oceania"],
        "resposta_correta": "Ásia",
        "dificuldade": "medio"
    },
    {
        "pergunta": "Quem pintou a Mona Lisa?",
        "opcoes": ["Leonardo da Vinci", "Michelangelo", "Pablo Picasso", "Vincent van Gogh"],
        "resposta_correta": "Leonardo da Vinci",
        "dificuldade": "medio"
    },
    {
        "pergunta": "Qual é o elemento químico representado por 'O' na tabela periódica?",
        "opcoes": ["Ouro", "Oxigênio", "Osmônio", "Ósmio"],
        "resposta_correta": "Oxigênio",
        "dificuldade": "medio"
    },
    {
        "pergunta": "Em que ano ocorreu a Revolução Francesa?",
        "opcoes": ["1789", "1812", "1776", "1804"],
        "resposta_correta": "1789",
        "dificuldade": "dificil"
    },
    {
        "pergunta": "Quem desenvolveu a Teoria da Relatividade?",
        "opcoes": ["Isaac Newton", "Nikola Tesla", "Albert Einstein", "Galileu Galilei"],
        "resposta_correta": "Albert Einstein",
        "dificuldade": "dificil"
    },
    {
        "pergunta": "Qual é o maior deserto do mundo?",
        "opcoes": ["Saara", "Antártico", "Gobi", "Kalahari"],
        "resposta_correta": "Antártico",
        "dificuldade": "dificil"
    },
    {
        "pergunta": "Em linguística, o que é um fonema?",
        "opcoes": [
            "A menor unidade sonora distintiva de uma língua",
            "Uma palavra que tem dois significados",
            "Um tipo de acento gráfico",
            "Uma regra de conjugação verbal"
        ],
        "resposta_correta": "A menor unidade sonora distintiva de uma língua",
        "dificuldade": "dificil"
    }
]

def main(page: ft.Page):
    page.title = "Show do Milhão 🎯"
    page.window_width = 500
    page.window_height = 600
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    perguntas = random.sample(perguntas_do_milhao, len(perguntas_do_milhao))
    pergunta_atual_indice = 0
    pontuacao = 0

    titulo = ft.Text("SHOW DO MILHÃO 💰", size=30, weight="bold", color="gold")
    texto_pergunta = ft.Text("", size=20, weight="bold", text_align="center", width=400)
    texto_status = ft.Text("", size=14, italic=True)
    botoes_opcao = []

    def mostrar_tela_inicial():
        page.clean()
        page.add(
            ft.Column(
                [
                    titulo,
                    ft.Text("Bem-vindo ao Show do Milhão! 💵"),
                    ft.ElevatedButton("INICIAR JOGO", on_click=iniciar_jogo),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )

    def iniciar_jogo(e):
        nonlocal pergunta_atual_indice, pontuacao, perguntas
        pergunta_atual_indice = 0
        pontuacao = 0
        perguntas = random.sample(perguntas_do_milhao, len(perguntas_do_milhao))
        carregar_pergunta()

    def carregar_pergunta():
        page.clean()
        if pergunta_atual_indice < len(perguntas):
            pergunta = perguntas[pergunta_atual_indice]
            texto_pergunta.value = pergunta["pergunta"]
            texto_status.value = f"Pergunta {pergunta_atual_indice + 1} de {len(perguntas)} | Prêmio: R$ {pontuacao * 1000}"
            botoes_opcao.clear()

            for opcao in pergunta["opcoes"]:
                btn = ft.ElevatedButton(
                    text=opcao,
                    on_click=verificar_resposta,
                    width=300,
                )
                botoes_opcao.append(btn)

            page.add(
                ft.Column(
                    [
                        titulo,
                        texto_status,
                        texto_pergunta,
                        *botoes_opcao,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                )
            )
        else:
            mostrar_tela_final()
        page.update()

    def verificar_resposta(e):
        nonlocal pergunta_atual_indice, pontuacao
        resposta_jogador = e.control.text
        resposta_correta = perguntas[pergunta_atual_indice]["resposta_correta"]

        if resposta_jogador == resposta_correta:
            pontuacao += 1
            pergunta_atual_indice += 1
            carregar_pergunta()
        else:
            mostrar_tela_final()

    def mostrar_tela_final():
        page.clean()
        page.add(
            ft.Column(
                [
                    ft.Text("🎉 FIM DE JOGO! 🎉", size=28, weight="bold", color="gold"),
                    ft.Text(f"Você acertou {pontuacao} perguntas!"),
                    ft.Text(f"Prêmio final: R$ {pontuacao * 1000},00"),
                    ft.ElevatedButton("JOGAR NOVAMENTE", on_click=iniciar_jogo),
                    ft.OutlinedButton("VOLTAR AO MENU", on_click=lambda e: mostrar_tela_inicial()),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
        page.update()

    mostrar_tela_inicial()


ft.app(target=main)
