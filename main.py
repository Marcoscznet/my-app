import flet as ft

def main(page: ft.Page):
    # Paleta de cores profissional
    COR_FUNDO = "#20232A"
    COR_COMPONENTE = "#323741"
    COR_DESTAQUE = "#00A896"
    COR_TEXTO_PRINCIPAL = "#F0F0F0"
    COR_TEXTO_SECUNDARIO = "#AAB0BB"

    # Configurações iniciais da página
    page.title = "App com Cores Refinadas"
    page.bgcolor = COR_FUNDO
    page.window.width = 350 # Ajustei a largura para uma melhor aparência mobile
    page.window.height = 600
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Texto que aparecerá a saudação
    texto_saudacao = ft.Text(color=COR_DESTAQUE, size=10, weight=ft.FontWeight.BOLD)
    texto_saudacao1 = ft.Text(color=COR_DESTAQUE, size=20, weight=ft.FontWeight.BOLD)

    # Campo de texto com o novo estilo
    txt_nome = ft.TextField(
        label="Qual o seu nome?",
        text_style=ft.TextStyle(color=COR_TEXTO_PRINCIPAL, size=16),
        label_style=ft.TextStyle(color=COR_TEXTO_SECUNDARIO),
        bgcolor=COR_COMPONENTE,
        border_color="transparent", # Borda sutil
        focused_border_color='INDIGO',
        border_radius=8,
        width=300
    )

    txt_nome2 = ft.TextField(
        label="Qual sua idade?",
        text_style=ft.TextStyle(color=COR_TEXTO_PRINCIPAL, size=16),
        label_style=ft.TextStyle(color=COR_TEXTO_SECUNDARIO),
        bgcolor=COR_COMPONENTE,
        border_color="transparent",  # Borda sutil
        focused_border_color='INDIGO',
        border_radius=8,
        width=400
    )
    # Função a ser chamada quando o botão for clicado
    def btn_click(e):
        if not txt_nome.value:
            txt_nome.error_text = "Por favor, digite seu nome"
            page.update()
        else:
            txt_nome.error_text = None # Limpa o erro se houver
            texto_saudacao.value = f"Olá, {txt_nome.value}!"
            texto_saudacao1.value = f"{'marcos'}:"
            page.update()

    # Botão com o novo estilo
    btn_ola = ft.ElevatedButton(
        text="Dizer Olá!",
        on_click=btn_click,
        icon="waving_hand",
        icon_color=COR_TEXTO_PRINCIPAL,
        bgcolor='OUTLINE',
        color=COR_TEXTO_PRINCIPAL,
        height=45,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),

            # --- ADIÇÕES PARA O EFEITO DE FOCO ---

            # 1. Adiciona uma camada de cor branca semitransparente ao passar o mouse
            overlay_color=ft.Colors.with_opacity(0.8, ft.Colors.INDIGO),

            # 2. Aumenta a "elevação" (sombra) do botão ao passar o mouse
            elevation={"hovered": 12, "": 8},

            # 3. Anima suavemente a mudança de cor e sombra
            animation_duration=200
        )
    )
    # Botão com o novo estilo
    btn_ola2 = ft.ElevatedButton(
        text="Dizer Olá!",
        on_click=btn_click,
        icon="waving_hand",
        icon_color=COR_TEXTO_PRINCIPAL,
        bgcolor='OUTLINE',
        color=COR_TEXTO_PRINCIPAL,
        height=45,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),

            # --- ADIÇÕES PARA O EFEITO DE FOCO ---

            # 1. Adiciona uma camada de cor branca semitransparente ao passar o mouse
            overlay_color=ft.Colors.with_opacity(0.8, ft.Colors.INDIGO),

            # 2. Aumenta a "elevação" (sombra) do botão ao passar o mouse
            elevation={"hovered": 12, "": 8},

            # 3. Anima suavemente a mudança de cor e sombra
            animation_duration=200
        )
    )

    # Adiciona os controles à página
    page.add(
        ft.Column(
            [
                txt_nome,
                txt_nome2,
                # Crie uma Row (linha) para agrupar os botões
                ft.Row(
                    [
                        btn_ola,
                        txt_nome,
                        btn_ola2
                    ],
                    # Opcional: Alinha os botões no centro da linha
                    alignment=ft.MainAxisAlignment.CENTER,
                    # Opcional: Adiciona espaço entre os botões
                    spacing=10
                ),
                texto_saudacao,
                texto_saudacao1
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20  # Espaçamento entre os elementos da Coluna
        )
    )

if __name__ == "__main__":
    ft.app(target=main)

