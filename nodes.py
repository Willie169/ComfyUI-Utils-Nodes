import os
import json
from typing_extensions import override
from comfy_api.latest import io, ui
import folder_paths


# fork of https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_text.py
class SaveTextNode_arbitrary_extension(io.ComfyNode):
    """Save text content to arbitrary extension"""

    CATEGORY = "ComfyUI-Utils-Nodes"

    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="SaveText",
            search_aliases=["save text", "write text", "export text"],
            display_name="Save Text",
            category="text",
            description="Save text content to a file in the output directory.",
            inputs=[
                io.String.Input("text", force_input=True),
                io.String.Input("filename_prefix", default="ComfyUI"),
                io.String.Input("format", default="txt"),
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

        file = f"{filename}_{counter:05}.{format}"
        filepath = os.path.join(full_output_folder, file)

        return io.NodeOutput(
            text,
            ui={
                "text": (text,),
                "files": [ui.SavedResult(file, subfolder, io.FolderType.output)],
            },
        )


NODE_CLASS_MAPPINGS = {
    "SaveTextNode_arbitrary_extension": SaveTextNode_arbitrary_extension
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "SaveTextNode_arbitrary_extension": "Save Text (Arbitrary Extension)"
}
