"""Uploads rendered videos / images to Cloudinary (free plan) and prints public direct links for Buffer.

  python upload.py <workspace>/creatives/<id>/<id>_9x16.mp4 <workspace>/creatives/<id>/<id>_4x5.mp4
  python upload.py --check          # only checks the key (no upload)

Key: CLOUDINARY_URL=cloudinary://KEY:SECRET@CLOUD_NAME in .env (Cloudinary console -> API Keys ->
"API environment variable"). Files go to the folder config.json -> hosting.folder (default "video-marketing"),
named after the file; uploading again overwrites. Links are also saved to the creative's links.json.
"""
import base64, hashlib, json, mimetypes, pathlib, sys, time, urllib.error, urllib.request, uuid

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ws as W


def creds(ws):
    v = (W.env("CLOUDINARY_URL", ws) or "").strip().strip('"').strip("'")
    if v.upper().startswith("CLOUDINARY_URL="): v = v.split("=", 1)[1].strip()   # pasted together with the prefix
    if not v.startswith("cloudinary://") or "@" not in v:
        sys.exit("No CLOUDINARY_URL in .env (format: cloudinary://KEY:SECRET@CLOUD_NAME).")
    keys, cloud = v[len("cloudinary://"):].rsplit("@", 1)
    key, secret = keys.split(":", 1)
    return key, secret, cloud


def sign(params, secret):
    return hashlib.sha1(("&".join(f"{k}={params[k]}" for k in sorted(params)) + secret).encode("utf-8")).hexdigest()


def multipart(fields, path):
    b = uuid.uuid4().hex; out = []
    for k, v in fields.items():
        out.append(f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode("utf-8"))
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    out.append(f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{path.name}\"\r\nContent-Type: {mime}\r\n\r\n".encode("utf-8"))
    out.append(path.read_bytes()); out.append(f"\r\n--{b}--\r\n".encode("utf-8"))
    return b"".join(out), f"multipart/form-data; boundary={b}"


def upload(path, ws):
    key, secret, cloud = creds(ws)
    folder = W.config(ws).get("hosting", {}).get("folder", "video-marketing")
    kind = "video" if path.suffix.lower() in (".mp4", ".mov", ".webm") else "image"
    params = {"folder": folder, "public_id": path.stem, "overwrite": "true", "timestamp": str(int(time.time()))}
    body, ctype = multipart({**params, "api_key": key, "signature": sign(params, secret)}, path)
    for attempt in range(4):   # big files: retry on a dropped connection (fixed name, so no duplicates)
        req = urllib.request.Request(f"https://api.cloudinary.com/v1_1/{cloud}/{kind}/upload", data=body, headers={"Content-Type": ctype})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                res = json.loads(r.read()); break
        except urllib.error.HTTPError as e:
            if e.code >= 500 and attempt < 3: time.sleep(10 * (attempt + 1)); continue
            sys.exit(f"Cloudinary {e.code}: {e.read().decode('utf-8', 'replace')[:500]}")
        except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
            if attempt == 3: sys.exit(f"Cloudinary: no connection ({e})")
            print(f"   connection dropped, retrying ({attempt + 1}/3)…", file=sys.stderr); time.sleep(10 * (attempt + 1))
    return res["secure_url"], res.get("bytes"), res.get("duration")


def check(ws):
    key, secret, cloud = creds(ws)
    req = urllib.request.Request(f"https://api.cloudinary.com/v1_1/{cloud}/usage",
                                 headers={"Authorization": "Basic " + base64.b64encode(f"{key}:{secret}".encode()).decode()})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: u = json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"Cloudinary {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
    cr = u.get("credits", {})
    print(f"Key works. Plan: {u.get('plan')}, credits used: {cr.get('usage')} of {cr.get('limit')} ({cr.get('used_percent')}%).")


if __name__ == "__main__":
    args = sys.argv[1:]
    ws = W.find_ws(args[0] if args and args[0] != "--check" else None)
    if not args or args == ["--check"]: check(ws); sys.exit(0)
    for p in map(lambda x: pathlib.Path(x).resolve(), args):
        url, size, dur = upload(p, ws)
        print(f"{url}  ({(size or 0) / 1e6:.1f} MB{f', {dur:.1f} s' if dur else ''})")
        links = p.parent / "links.json"
        d = json.loads(links.read_text(encoding="utf-8")) if links.exists() else {}
        d[p.name] = url
        links.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
