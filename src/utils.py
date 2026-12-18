import flet as ft
import os

@ft.component
def DirEntryTreeComponent(top_level: str):
    current_dir, set_current_dir = ft.use_state(top_level)

    def generate_tree(path):
        async def handle_dir_change(e):
            set_current_dir(e.control.data)
        async def open_file(e):
            file = e.control.data
            file_path: str = file.path
            print(f"{file_path=}")
            print(f"{os.path.realpath(file_path)=}")

            with open(file_path, "r") as f:
                ft.context.page.session.store.set(
                    "file.open_request",
                    {
                        "name": file.name,
                        "content": f.read(),
                        "path": file_path,
                    }
                )
            await ft.context.page.push_route("/editor")

        tree = []
        if not current_dir == top_level:
            tree.append(
                ft.TextButton(
                    f"{os.path.dirname(os.path.relpath(current_dir, "storage"))}",
                    icon=ft.Icons.ARROW_BACK,
                    data=os.path.dirname(current_dir),
                    on_click=handle_dir_change
                )
            )
        for item in os.scandir(path):
            if os.path.isfile(item):
                tree.append(
                    ft.TextButton(
                        f"{item.name}",
                        icon=ft.Icon(ft.Icons.FILE_OPEN),
                        style=ft.ButtonStyle(
                            alignment=ft.Alignment.CENTER_LEFT,
                        ),
                        data=item,
                        on_click=open_file,
                    )
                )
            if os.path.isdir(item):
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

    return ft.ListView(
        controls=generate_tree(current_dir)
    )
