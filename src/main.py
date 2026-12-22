import flet as ft
#import flet_permission_handler as ftph
import os
from dataclasses import dataclass
from utils import DirEntryTreeComponent

FLET_APP_STORAGE_DATA = os.getenv("FLET_APP_STORAGE_DATA")
DEFAULT_USER_DATA_PATH = os.path.join(FLET_APP_STORAGE_DATA, "user")

# Ensures data/user/ exists
os.makedirs(DEFAULT_USER_DATA_PATH, exist_ok=True)

@dataclass
@ft.observable
class EditorState:
    content: str = ""
    file_name: str = ""
    file_path: str = ""

    def save_content(
        self,
        value: str,
    ):
        """
        Updates content and saves the current working file on disk.
        """
        self.content = value
        self._save_file(self.file_path)

    def _save_file(self, file_path: str):
        path = file_path
        print(f"{path=}")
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
    return ft.View(
        route="/",
        controls=[
            ft.SafeArea(
                content=ft.Container(
                    padding=8,
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "Your files",
                                theme_style=ft.TextThemeStyle.HEADLINE_LARGE,
                            ),
                            DirEntryTreeComponent(DEFAULT_USER_DATA_PATH),
                        ],
                    ),
                    expand=True,
                ),
                expand=True,
            ),
        ],
    )

@ft.component
def EditorView():
    editorState, _ = ft.use_state(EditorState())

    file_open_request: dict[str, str] = ft.context.page.session.store.get("file.open_request")
    if file_open_request["first_load"] == True:
        editorState.content = file_open_request["content"]
        editorState.file_name = file_open_request["name"]
        editorState.file_path = file_open_request["path"]
        
        file_open_request["first_load"] = False

    return ft.View(
        route="/editor",
        bottom_appbar=ft.BottomAppBar(
            bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    ft.IconButton(
                        ft.Icons.ARROW_BACK,
                        on_click=lambda e: ft.context.page.navigate("/"),
                    ),
                    ft.IconButton(ft.Icons.SEARCH),
                    ft.IconButton(ft.Icons.SETTINGS),
                ],
            ),
        ),
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Container(
                    padding=8,
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                editorState.file_name,
                                theme_style=ft.TextThemeStyle.HEADLINE_MEDIUM,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.TextField(
                                editorState.content,
                                expand=True,
                                hint_text="Write your ideas here...",
                                multiline=True,
                                border=ft.NoInputBorder(),
                                on_change=lambda e: editorState.save_content(
                                    e.control.value,
                                )
                            ),
                        ],
                    ),
                ),
            ),
        ],
    )

@ft.component
def MambaWritter():
    return ft.Router(
        [
            ft.Route(
                index=True,
                component=FileManagerView,
            ),
            ft.Route(
                path="/editor",
                component=EditorView,
            )
        ],
        manage_views=True,
    )


if __name__ == "__main__":
    ft.run(lambda page: page.render_views(MambaWritter))
