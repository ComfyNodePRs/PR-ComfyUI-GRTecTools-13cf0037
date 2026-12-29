"""Sequential Prompt node: output one line at a time from a text block."""

_STATE = {"index": 0, "text": None}


class SequentialPrompt:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prompts": ("STRING", {"multiline": True, "default": ""}),
                "reset": ("BOOLEAN", {"default": False}),
                "loop": ("BOOLEAN", {"default": True}),
            }
        }

    RETURN_TYPES = ("STRING", "INT")
    RETURN_NAMES = ("prompt", "index")
    FUNCTION = "next_prompt"
    CATEGORY = "GRTec/prompt"

    @classmethod
    def IS_CHANGED(cls, prompts, reset, loop):
        return float("nan")

    def next_prompt(self, prompts, reset, loop):
        lines = [line.strip() for line in prompts.splitlines()
                 if line.strip()]
        if not lines:
            return ("", 0)
        if reset or _STATE["text"] != prompts:
            _STATE["index"] = 0
            _STATE["text"] = prompts
        index = _STATE["index"]
        if index >= len(lines):
            if loop:
                index = 0
            else:
                index = len(lines) - 1
        _STATE["index"] = index + 1
        print(f"[GRTec Sequential Prompt] {index + 1}/{len(lines)}: "
              f"{lines[index]}")
        return (lines[index], index)


NODE_CLASS_MAPPINGS = {"SequentialPrompt": SequentialPrompt}
NODE_DISPLAY_NAME_MAPPINGS = {"SequentialPrompt": "Sequential Prompt"}
