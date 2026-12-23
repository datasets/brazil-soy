"""Download the soy rows of IBGE's yearly municipal crop survey (Produção Agrícola Municipal, table 1612).
    python3 scripts/fetch.py        (standard library only)

Writes the API's answers to archive/ unchanged, and archive/sources.json (URL, bytes, sha256, date):
soy.json    soy for Brazil, the five regions and the 27 states
crops.json  soy, maize, sugar cane, rice, beans and cotton for Brazil
table.json  IBGE's description of the table (variables, units, first and last year)
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
API = "https://servicodados.ibge.gov.br/api/v3/agregados/1612/"
VALUES = API + "periodos/all/variaveis/109%7C216%7C214%7C112?localidades="  # planted, harvested, tonnes, yield
URLS = {"soy.json": VALUES + "N1[all]%7CN2[all]%7CN3[all]&classificacao=81[2713]",
        "crops.json": VALUES + "N1[all]&classificacao=81[2713,2711,2696,2692,2702,2689]",
        "table.json": API + "metadados"}


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90) as r:
                body = r.read()
            json.loads(body)  # an error page is not JSON
            return body
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(5 * attempt)


files = []
bodies = {name: get(url) for name, url in URLS.items()}  # fetch all before writing any
for name, body in bodies.items():
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": URLS[name], "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{name}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
