"""Generate an article header image. OpenAI (GPT image) first, Grok (xAI) as fallback.

Usage: python3 src/make_image.py <slug> "<scene>" ["<ignored icons>"]
  scene: what the picture shows for this article (no text, no brands).
  A third argument is accepted for older routine prompts and ignored (the style has no icon circles).

Keys live in the cloud environment as network secrets (added to requests automatically,
never visible here or in the repo): one for api.openai.com and one for api.x.ai.
OPENAI_API_KEY / XAI_API_KEY environment variables also work.
Optional: IMAGE_PROVIDER=openai|grok to force one, OPENAI_IMAGE_MODEL, XAI_IMAGE_MODEL.

Writes src/assets/post-<slug>.webp (1536x864) and .jpg (1200x675) and prints the JSON
snippet to put under "image" in the article file.
Exit code 2 = no key or no network for every provider: publish without an image and flag it.
Exit code 3 = provider API error."""
import os, sys, json, base64, io, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))

STYLE = ("Editorial illustration for a consumer guide website, 16:9 landscape. Clean modern illustrated style with soft "
         "texture and gentle gradients, simplified shapes, calm and hopeful mood, bright natural daylight on a clean white and "
         "very pale background. Palette: deep plum purple (#331542) for roofs, panels and outlines, warm amber and golden sun "
         "tones (#F7A219), soft lavender, warm off-white, with small touches of natural green. "
         "Scene: {scene}. Keep the main subjects in the middle band of the frame, with simple sky above and simple ground "
         "below so the image can be cropped. People are seen from behind or far away, faces not visible. Nothing luxurious "
         "or salesy, no dark or gloomy backgrounds. Absolutely no text, letters, numbers, logos, brand names or signage anywhere, "
         "including on documents, screens and panels.")

def post(url, body, key_env):
    headers = {"Content-Type": "application/json"}
    key = os.environ.get(key_env)
    if key:  # otherwise the environment's network secret adds the Authorization header on the way out
        headers["Authorization"] = "Bearer " + key
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=240) as r:
        return json.load(r)

def openai_models():
    """Image model ids this key can use, newest first (gpt-image-2 before gpt-image-1)."""
    headers = {}
    if os.environ.get("OPENAI_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["OPENAI_API_KEY"]
    req = urllib.request.Request("https://api.openai.com/v1/models", headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        ids = [m["id"] for m in json.load(r).get("data", []) if m.get("id", "").startswith("gpt-image")]
    return sorted(ids, reverse=True)

def openai_image(prompt):
    first = os.environ.get("OPENAI_IMAGE_MODEL", "gpt-image-2")
    tried = []
    candidates = [first]
    while candidates:
        model = candidates.pop(0)
        if model in tried:
            continue
        tried.append(model)
        try:
            data = None
            for quality in (os.environ.get("OPENAI_IMAGE_QUALITY", "medium"), "medium", "low"):
                try:
                    data = post("https://api.openai.com/v1/images/generations",
                                {"model": model, "prompt": prompt, "size": "1536x1024", "quality": quality, "n": 1}, "OPENAI_API_KEY")
                    break
                except urllib.error.HTTPError as e:
                    if e.code < 500:
                        raise
                    print(f"openai {model} {quality}: HTTP {e.code}, retrying", file=sys.stderr); time.sleep(5)
                except (TimeoutError, OSError) as e:
                    if isinstance(e, urllib.error.HTTPError):
                        raise
                    print(f"openai {model} {quality}: {e}, retrying", file=sys.stderr); time.sleep(5)
            if data is None:
                raise urllib.error.URLError("OpenAI kept failing (5xx or timeout)")
            item = data["data"][0]
            raw = base64.b64decode(item["b64_json"]) if item.get("b64_json") else urllib.request.urlopen(item["url"], timeout=120).read()
            return raw, model
        except urllib.error.HTTPError as e:
            if e.code != 400 or len(tried) > 1:
                raise
            # model name not available (renamed or not enabled for this key): try what the key can use
            try:
                candidates += [m for m in openai_models() if m not in tried]
            except Exception:
                pass
            if not candidates:
                raise
    raise RuntimeError("no OpenAI image model available")

def grok_image(prompt):
    model = os.environ.get("XAI_IMAGE_MODEL", "grok-imagine-image-quality")
    body = {"model": model, "prompt": prompt, "n": 1, "response_format": "b64_json", "aspect_ratio": "16:9"}
    try:
        data = post("https://api.x.ai/v1/images/generations", body, "XAI_API_KEY")
    except urllib.error.HTTPError as e:
        if e.code != 400:
            raise
        body.pop("aspect_ratio"); data = post("https://api.x.ai/v1/images/generations", body, "XAI_API_KEY")
    item = data["data"][0]
    raw = base64.b64decode(item["b64_json"]) if item.get("b64_json") else urllib.request.urlopen(item["url"], timeout=120).read()
    return raw, model

def ensure_pil():
    """Pillow must import before we spend API credits. Some sandboxes ship a broken system Pillow for the
    default python3: re-run this script with another interpreter that has a working one, or install it."""
    try:
        from PIL import Image  # noqa: F401
        return
    except ImportError:
        pass
    import shutil, subprocess
    if not os.environ.get("MAKE_IMAGE_REEXEC"):
        for cand in ("python3.13", "python3.12", "python3.11", "python3.10", "python3"):
            exe = shutil.which(cand)
            if not exe or os.path.realpath(exe) == os.path.realpath(sys.executable):
                continue
            if subprocess.run([exe, "-c", "from PIL import Image"], capture_output=True).returncode == 0:
                os.environ["MAKE_IMAGE_REEXEC"] = "1"
                os.execv(exe, [exe] + sys.argv)
    for args in (["--user"], ["--break-system-packages"], ["--user", "--break-system-packages"]):
        r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--force-reinstall", "--no-deps", "pillow"] + args,
                           capture_output=True)
        if r.returncode == 0:
            break
    import importlib, site
    importlib.invalidate_caches()
    for k in [k for k in sys.modules if k == "PIL" or k.startswith("PIL.")]:
        del sys.modules[k]
    sys.path.insert(0, site.getusersitepackages())
    try:
        from PIL import Image  # noqa: F401
    except ImportError as e:
        print(f"NO_PIL: could not load Pillow ({e})"); sys.exit(2)

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    ensure_pil()
    slug, scene = sys.argv[1], sys.argv[2]
    prompt = STYLE.format(scene=scene)
    forced = os.environ.get("IMAGE_PROVIDER")
    providers = [p for p in (("openai", openai_image), ("grok", grok_image)) if not forced or p[0] == forced]
    raw = model = None; errors = []; api_error = False
    for name, fn in providers:
        try:
            raw, model = fn(prompt); break
        except urllib.error.HTTPError as e:
            msg = e.read()[:200]
            if e.code in (401, 403):
                errors.append(f"{name}: NO_KEY ({e.code})")
            else:
                api_error = True; errors.append(f"{name}: API_ERROR {e.code} {msg!r}")
        except (urllib.error.URLError, OSError) as e:
            errors.append(f"{name}: NO_NETWORK ({e})")
    if raw is None:
        print("; ".join(errors)); sys.exit(3 if api_error else 2)
    if errors:
        print("Note: " + "; ".join(errors) + f" -> used {model}", file=sys.stderr)

    from PIL import Image
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    w, h = im.size
    th = int(w * 9 / 16)
    if th <= h:  # trim top and bottom evenly to 16:9
        top = (h - th) // 2
        im = im.crop((0, top, w, top + th))
    else:
        tw = int(h * 16 / 9); left = (w - tw) // 2
        im = im.crop((left, 0, left + tw, h))
    out = os.path.join(HERE, "assets")
    im.resize((1536, 864), Image.LANCZOS).save(os.path.join(out, f"post-{slug}.webp"), "WEBP", quality=82, method=6)
    im.resize((1200, 675), Image.LANCZOS).save(os.path.join(out, f"post-{slug}.jpg"), "JPEG", quality=85, optimize=True)
    print(json.dumps({"src": f"images/post-{slug}.webp", "width": 1536, "height": 864,
                      "og": f"images/post-{slug}.jpg", "alt": "<write a short literal description of the picture>",
                      "model": model}, indent=2))

if __name__ == "__main__":
    main()
