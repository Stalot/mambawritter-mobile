import flet as ft
#import flet_permission_handler as ftph
import os
from dataclasses import dataclass

FLET_APP_STORAGE_DATA = os.getenv("FLET_APP_STORAGE_DATA")
DEFAULT_USER_DATA_PATH = os.path.join(FLET_APP_STORAGE_DATA, "user")

# Ensures data/user/ exists
os.makedirs(DEFAULT_USER_DATA_PATH, exist_ok=True)

@dataclass
@ft.observable
class TextboxState:
    content: str = ""

    def save_content(self,
                    value: str,
                    file_name: str):
        """
        Updates content and saves the current working file on disk.
        """
        self.content = value
        self._save_file(file_name)

    def _save_file(self, file_name: str):
        path = os.path.join(DEFAULT_USER_DATA_PATH, file_name)
        with open(path, "w") as file:
            file.write(self.content)

#@ft.component
#def EditorView():
    #app_bar_title, set_app_bar_title = ft.use_state("Untitled.txt")
    #textboxState, _ = ft.use_state(TextboxState())

    #app_bar: ft.AppBar = ft.AppBar(
        #leading=ft.PopupMenuButton(
            #icon=ft.Icons.MENU,
            #items=[
                #ft.PopupMenuItem(
                    #"File manager",
                    #on_click=lambda e: ft.context.page.navigate("/file-manager"),
                #),
                #ft.PopupMenuItem("Settings"),
            #]
        #),
        #title=ft.Text(f"{app_bar_title}"),
        #actions=[
            #ft.IconButton(ft.Icons.MORE_VERT),
        #],
    #)

    #textfield: ft.TextField = ft.TextField(
        #expand=True,
        #value=textboxState.content,
        #hint_text="Write your ideas here...",
        #multiline=True,
        #border=ft.NoInputBorder(),
        #on_change=lambda e: textboxState.save_content(
            #e.control.value,
            #app_bar_title,
        #),
    #)

    #content = ft.SafeArea(
        #expand=True,
        #content=ft.Column(
            #expand=True,
            #controls=[
                #textfield,
            #]
        #)
    #)
    #this_view = ft.View(
        #route="/",
        #appbar=app_bar,
        #controls=content,
    #)
    #return this_view
    #return content

#@ft.component
#def App():
    #router = ft.Router(
        #[
            #ft.Route(
                #path="/",
                #component=EditorView,
                #children=[
                    #ft.Route(
                        #path="file-manager",
                        #component=FileManagerView,
                    #),
                #],
            #),
        #],
        #manage_views=True,
    #)
    #return router

@ft.component
def FileManagerView():
    current_dir, set_current_dir = ft.use_state(DEFAULT_USER_DATA_PATH)

    def generate_tree(path):
        async def handle_dir_change(e):
            set_current_dir(e.control.data)

        tree = []
        if not current_dir == DEFAULT_USER_DATA_PATH:
            tree.append(
                ft.TextButton(
                    f"{os.path.dirname(os.path.relpath(current_dir, "storage"))}",
                    icon=ft.Icons.ARROW_BACK,
                    data=os.path.dirname(current_dir),
                    on_click=handle_dir_change
                )
            )
        for item in os.scandir(path):
            if os.path.isfile(item):                                       tree.append(
                    ft.TextButton(
                        f"{item.name}",
                        icon=ft.Icon(ft.Icons.FILE_OPEN),
                        style=ft.ButtonStyle(
                            alignment=ft.Alignment.CENTER_LEFT,
                        )
                    )
                )
            elif os.path.isdir(item):
                tree.append(
                    ft.TextButton(
                        f"{item.name}",
                        icon=ft.Icon(ft.Icons.FOLDER),
                        data=item.path,
                        style=ft.ButtonStyle(
                            alignment=ft.Alignment.CENTER_LEFT,
                        ),
                        on_click=handle_dir_change,
                    )
                )
        return tree

    return ft.View(
        route="/",
        controls=[
            ft.Container(
                padding=20,
                content=ft.SafeArea(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "Your files",
                                theme_style=ft.TextThemeStyle.HEADLINE_LARGE,
                            ),
                            ft.ListView(
                                controls=generate_tree(current_dir),
                            )
                        ],
                    )
                ),
            ),
        ],
    )

@ft.component
def EditorView():
    return ft.View(
        bottom_appbar=ft.BottomAppBar(
            bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    ft.IconButton(ft.Icons.MENU),
                    ft.IconButton(ft.Icons.SEARCH),
                    ft.IconButton(ft.Icons.SETTINGS),
                ],
            ),
        ),
        controls=[
            ft.SafeArea(
                content=ft.Text("Hello, world!")
            ),
        ]
    )

@ft.component
def MambaWritter():
    return ft.Router(
        [
            ft.Route(
                index=True,
                component=FileManagerView,
            )
        ],
        manage_views=True,
    )


if __name__ == "__main__":
    ft.run(lambda page: page.render_views(MambaWritter))
