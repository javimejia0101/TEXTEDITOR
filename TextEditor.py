import flet as ft
 
def main(page: ft.Page):
    palabras = ft.Text("palabras= 0")
    caracteres = ft.Text("caractere= 0")
 
    def update(e):
        texto = pagina.value
        cara = 0
        pala = 0
        en_pala = False
 
 
        for i in texto:
            cara += 1
            if i != " " and not en_pala:
                pala += 1
                en_pala = True
            if i == " ":
                en_pala = False
 
        palabras.value = "palabras= " + str(pala)
        caracteres.value = "caracteres= " + str(cara)
        page.update()
 
    def clear(e):
        pagina.value = ""
        update(None)
 
    pagina = ft.TextField(on_change=update)
    page.add(pagina, ft.Row([palabras, caracteres]), ft.ElevatedButton("Quita todo", on_click=clear))
 
ft.app(target=main)