"""ComfyUI custom nodes for GPT Image 3 via BeatAPI (gpt-image-2.6-flare-beta)."""
from __future__ import annotations

import io
import urllib.request
from typing import Any, Dict, Tuple

from .beatapi_client import (
    DEFAULT_MODEL,
    extract_media_url,
    resolve_model,
    submit_and_poll,
    tensor_to_png_bytes,
    upload_png_bytes,
)

MODELS = ["gpt-image-2.6-flare-beta","gpt-image-2.6-sunburst-beta","gpt-image-2.6-flare","gpt-image-2.6-sunburst","gpt-image-2.5-flare"]
RESOLUTIONS = ["1K","2K","4K"]
ASPECT_RATIOS = ["auto","1:1","3:2","2:3","4:3","3:4","5:4","4:5","16:9","9:16","2:1","1:2","3:1","1:3","21:9","9:21"]


def _url_to_comfy_image(url: str) -> Any:
    import numpy as np
    from PIL import Image

    with urllib.request.urlopen(url, timeout=60) as resp:
        raw = resp.read()
    img = Image.open(io.BytesIO(raw)).convert("RGB")
    arr = np.asarray(img, dtype=np.float32) / 255.0
    try:
        import torch
        return torch.from_numpy(arr)[None, ...]
    except ImportError:
        return arr[None, ...]


class BeatAPIGptImage3ImageNode:
    """Generate or edit 1K–4K images with GPT Image 3 on BeatAPI (gpt-image-2.6-flare-beta)."""

    CATEGORY = "BeatAPI/GPT Image 3"
    RETURN_TYPES = ("IMAGE", "STRING", "STRING")
    RETURN_NAMES = ("image", "image_url", "task_id")
    FUNCTION = "generate"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "model": (MODELS, {"default": DEFAULT_MODEL}),
                "resolution": (RESOLUTIONS, {"default": "1K"}),
                "aspect_ratio": (ASPECT_RATIOS, {"default": "auto"}),
                "output_format": (["png","gif"], {"default": "png"}),
                
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "custom_model_override": ("STRING", {"default": ""}),
                
                "reference_image_1": ("IMAGE",),
                "reference_image_2": ("IMAGE",),
                "poll_timeout": ("INT", {"default": 180, "min": 20, "max": 600}),
            },
        }

    def generate(
        self,
        prompt: str,
        model: str,
        resolution: str,
        aspect_ratio: str,
        output_format: str = "png",
        
        api_key: str = "",
        custom_model_override: str = "",
        background: str = "AUTO",
        task: str = "none",
        reference_image_1: Any = None,
        reference_image_2: Any = None,
        poll_timeout: int = 180,
    ) -> Tuple[Any, str, str]:
        payload: Dict[str, Any] = {
            "model": resolve_model(custom_model_override or model),
            "prompt": prompt,
        }
        payload["output_format"] = output_format
        
        if output_format != "gif":
            payload["resolution"] = resolution
            payload["aspect_ratio"] = aspect_ratio
        
        ref_urls = []
        for img in (reference_image_1, reference_image_2):
            if img is not None:
                ref_urls.append(upload_png_bytes(tensor_to_png_bytes(img), api_key))
        if ref_urls:
            payload["images"] = ref_urls

        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        image_url = extract_media_url(task)
        return (_url_to_comfy_image(image_url), image_url, str(task["id"]))


NODE_CLASS_MAPPINGS = {
    "BeatAPIGptImage3ImageNode": BeatAPIGptImage3ImageNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BeatAPIGptImage3ImageNode": "BeatAPI GPT Image 3 Image (gpt-image-2.6-flare-beta)",
}
