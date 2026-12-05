import flet as ft


def main(page: ft.Page):
    page.title = "Sanagyç"
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    san = ft.Text("0", size=60, weight=ft.FontWeight.BOLD)

    def artdyr(e):
        san.value = str(int(san.value) + 1)
        page.update()

    def azalt(e):
        san.value = str(int(san.value) - 1)
        page.update()

    def nol(e):
        san.value = "0"
        page.update()

    page.add(
        ft.Text("Sanagyç", size=28),
        san,
        ft.Row(
            [
                ft.ElevatedButton("-", on_click=azalt),
                ft.ElevatedButton("+", on_click=artdyr),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        ft.TextButton("Nollamak", on_click=nol),
    )


if hasattr(ft, "run"):
    ft.run(main)
else:
    ft.app(target=main)
