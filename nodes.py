import os
from typing_extensions import override
from comfy_api.latest import io, ComfyExtension, ui
import folder_paths


# Modified from https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_text.py
class SaveTextNodeArbitraryExtension(io.ComfyNode):
    """Save text content to arbitrary extension"""

    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="SaveTextArbitraryExtension_willie169",
            display_name="Save Text (Arbitrary Extension)",
            category="ComfyUI-Utils-Nodes",
            description="Save text content to a file in the output directory with arbitrary extension.",
            inputs=[
                io.String.Input("text", force_input=True),
                io.String.Input("filename_prefix", default="ComfyUI"),
                io.String.Input("format", default=".txt"),
            ],
            outputs=[io.String.Output(display_name="text")],
            is_output_node=True,
        )

    @classmethod
    def execute(cls, text, filename_prefix, format):
        full_output_folder, filename, counter, subfolder, filename_prefix = (
            folder_paths.get_save_image_path(
                filename_prefix,
                folder_paths.get_output_directory(),
                1,
                1,
            )
        )

        file = f"{filename}_{counter:05}{format}"
        filepath = os.path.join(full_output_folder, file)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(text)

        return io.NodeOutput(
            text,
            ui={
                "text": (text,),
                "files": [ui.SavedResult(file, subfolder, io.FolderType.output)],
            },
        )


class LoadTextNode(io.ComfyNode):

    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="LoadText_willie169",
            display_name="Load Text",
            category="ComfyUI-Utils-Nodes",
            inputs=[
                io.String.Input("filepath", default=""),
            ],
            outputs=[
                io.String.Output(display_name="text"),
            ],
        )

    @classmethod
    def execute(cls, filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()

        return io.NodeOutput(text)


class MyExtension(ComfyExtension):
    @override
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [SaveTextNodeArbitraryExtension, LoadTextNode]


async def comfy_entrypoint() -> MyExtension:
    return MyExtension()
