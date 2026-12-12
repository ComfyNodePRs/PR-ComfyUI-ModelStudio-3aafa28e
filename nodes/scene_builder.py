"""SceneBuilder : affiche "hello world" et le renvoie en sortie."""


class SceneBuilder:
    CATEGORY = "ModelStudio"
    FUNCTION = "build"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("texte",)

    @classmethod
    def INPUT_TYPES(cls):
        # La zone de texte est ce qui affiche "hello world" sur le node.
        return {"required": {"texte": ("STRING", {"multiline": True, "default": "hello world"})}}

    def build(self, texte):
        return (texte,)


NODE_CLASS_MAPPINGS = {"ModelStudio_SceneBuilder": SceneBuilder}
NODE_DISPLAY_NAME_MAPPINGS = {"ModelStudio_SceneBuilder": "SceneBuilder"}
