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

@ft.component
def FileManagerView():
    current_dir, set_current_dir = ft.use_state(DEFAULT_USER_DATA_PATH)
    app_bar = ft.AppBar(
        title="File manager",
    ) 

    def generate_tree(path):
        async def handle_dir_change(e):
            set_current_dir(e.control.data)

        tree = []
        if not current_dir == DEFAULT_USER_DATA_PATH:
            tree.append(
                ft.TextButton(
                    "Return",
                    data=os.path.dirname(current_dir),
                    on_click=handle_dir_change
                )
            )
        for item in os.scandir(path):
            if os.path.isfile(item):
                tree.append(
                    ft.TextButton(
                        f"file: {item.name}",
                    )
                )
            elif os.path.isdir(item):
                tree.append(
                    ft.TextButton(
                        f"folder: {item.name}",
                        data=item.path,
                        on_click=handle_dir_change,
                    )
                )
        return tree

    content = ft.Column(
        controls=[
            ft.ListView(
                controls=generate_tree(current_dir)
            ),
        ],
    )
    this_view: ft.View = ft.View(
        route="/file-manager",
        controls=content,
        appbar=app_bar,
    )
    return this_view

@ft.component
def EditorView():
    app_bar_title, set_app_bar_title = ft.use_state("Untitled.txt")
    textboxState, _ = ft.use_state(TextboxState())

    app_bar: ft.AppBar = ft.AppBar(
        leading=ft.PopupMenuButton(
            icon=ft.Icons.MENU,
            items=[
                ft.PopupMenuItem(
                    "File manager",
                    on_click=lambda e: ft.context.page.navigate("/file-manager"),
                ),
                ft.PopupMenuItem("Settings"),
            ]
        ),
        title=ft.Text(f"{app_bar_title}"),
        actions=[
            ft.IconButton(ft.Icons.MORE_VERT),
        ],                                                     )

    textfield: ft.TextField = ft.TextField(
        expand=True,
        value=textboxState.content,
        hint_text="Write your ideas here...",
        multiline=True,
        border=ft.NoInputBorder(),
        on_change=lambda e: textboxState.save_content(
            e.control.value,
            app_bar_title,
        ),
    )

    content = ft.SafeArea(
        expand=True,
        content=ft.Column(
            expand=True,
            controls=[
                textfield,
            ]
        )
    )
    this_view = ft.View(
        route="/",
        appbar=app_bar,
        controls=content,
    )
    return this_view

@ft.component
def App():
    router = ft.Router(
        [
            ft.Route(
                path="/",
                component=EditorView,
                children=[
                    ft.Route(
                        path="file-manager",
                        component=FileManagerView,
                    ),
                ],
            ),
        ],
        manage_views=True,
    )
    return router

if __name__ == "__main__":
    ft.run(lambda page: page.render_views(App))
