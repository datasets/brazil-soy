"""Build data/*.csv from archive/*.json (IBGE, Produção Agrícola Municipal, table 1612).
    python3 scripts/build.py        (standard library only)

brazil.csv          soy in the whole country, one row per year since 1974
states.csv          soy in each of the 27 states, one row per state and year
states-summary.csv  soy planted in each state in 1990 and in the newest year
crops.csv           soy and five other crops in the whole country, one row per crop and year

IBGE's symbols: "-" is a true zero and becomes 0; "..." (not available), ".." (does not apply) and "X" (withheld)
become blanks. A yield where nothing was harvested is blank. The build stops if a variable, unit, crop, state or
symbol changes, a year is missing, the states don't add up to their region and to Brazil, more is harvested than
planted, or a yield isn't tonnes divided by hectares.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIRST, FIRST_PLANTED, THEN = 1974, 1988, 1990
VARS = {"109": ("planted", "Área plantada", ("Hectares", "")), "216": ("harvested", "Área colhida", ("Hectares",)),
        "214": ("tonnes", "Quantidade produzida", ("Toneladas",)),
        "112": ("yield", "Rendimento médio da produção", ("Quilogramas por Hectare",))}
CROPS = {"2713": ("Soja (em grão)", "Soy"), "2711": ("Milho (em grão)", "Maize"), "2696": ("Cana-de-açúcar", "Sugar cane"),
         "2692": ("Arroz (em casca)", "Rice"), "2702": ("Feijão (em grão)", "Beans"),
         "2689": ("Algodão herbáceo (em caroço)", "Cotton")}
REGIONS = {"1": "North", "2": "Northeast", "3": "Southeast", "4": "South", "5": "Centre-West"}
STATES = {"11": "Rondônia", "12": "Acre", "13": "Amazonas", "14": "Roraima", "15": "Pará", "16": "Amapá", "17": "Tocantins",
          "21": "Maranhão", "22": "Piauí", "23": "Ceará", "24": "Rio Grande do Norte", "25": "Paraíba", "26": "Pernambuco",
          "27": "Alagoas", "28": "Sergipe", "29": "Bahia", "31": "Minas Gerais", "32": "Espírito Santo",
          "33": "Rio de Janeiro", "35": "São Paulo", "41": "Paraná", "42": "Santa Catarina", "43": "Rio Grande do Sul",
          "50": "Mato Grosso do Sul", "51": "Mato Grosso", "52": "Goiás", "53": "Distrito Federal"}
STARTS = {"17": 1989, "50": 1979}  # split from Goiás and from Mato Grosso


def stop(msg):
    raise SystemExit(f"build: {msg}")


def number(s, where):
    if s == "-":
        return 0
    if s in ("...", "..", "X", "x"):
        return None
    if not s.isdigit():
        stop(f"unexpected value {s!r} for {where}")
    return int(s)


def load(name):
    out = {}  # (crop code, level, place code, year) -> measure -> number
    data = json.loads((ROOT / "archive" / name).read_text(encoding="utf-8"))
    if sorted(v["id"] for v in data) != sorted(VARS):
        stop(f"{name}: variables changed")
    for v in data:
        what, label, units = VARS[v["id"]]
        if v["variavel"] != label or v["unidade"].strip() not in units:
            stop(f"{name}: variable renamed or unit changed: {v['variavel']} ({v['unidade']})")
        for r in v["resultados"]:
            ((crop, crop_name),) = r["classificacoes"][0]["categoria"].items()
            if crop not in CROPS or CROPS[crop][0] != crop_name:
                stop(f"{name}: crop renamed or recoded: {crop} {crop_name}")
            for s in r["series"]:
                level, place = s["localidade"]["nivel"]["id"], s["localidade"]["id"]
                if level == "N3" and STATES.get(place) != s["localidade"]["nome"]:
                    stop(f"{name}: state renamed or recoded: {s['localidade']}")
                for y, x in s["serie"].items():
                    cell = out.setdefault((crop, level, place, int(y)), {})
                    if what in cell:
                        stop(f"{name}: repeated key {crop} {place} {y} {what}")
                    cell[what] = number(x, (crop, place, y, what))
    return out


def check(key, c):
    year = key[3]
    if set(c) != {"planted", "harvested", "tonnes", "yield"}:
        stop(f"measure missing for {key}")
    if year < FIRST_PLANTED and c["planted"] is not None:
        stop(f"planted area before {FIRST_PLANTED}: {key}")
    if c["planted"] is not None and c["harvested"] is not None and c["harvested"] > c["planted"]:
        stop(f"more harvested than planted: {key}")
    if not c["harvested"]:
        c["yield"] = None
    else:
        # hectares, tonnes and the yield are each rounded, or cut, to a whole number
        low, high = (c["tonnes"] - 1) * 1000 / (c["harvested"] + 1), (c["tonnes"] + 1) * 1000 / max(c["harvested"] - 1, 0.5)
        if not low - 1 <= c["yield"] <= high + 1:
            stop(f"yield is not tonnes / hectares: {key} {c}")


soy, crops = load("soy.json"), load("crops.json")
last = max(k[3] for k in soy)
years = range(FIRST, last + 1)
table = json.loads((ROOT / "archive" / "table.json").read_text(encoding="utf-8"))
if (table["periodicidade"]["inicio"], table["periodicidade"]["fim"]) != (FIRST, last):
    stop(f"IBGE's description says {table['periodicidade']}, the data {FIRST}-{last}")
want = {("2713", lv, p, y) for lv, ps in (("N1", ["1"]), ("N2", REGIONS), ("N3", STATES)) for p in ps for y in years}
if set(soy) != want or set(crops) != {(c, "N1", "1", y) for c in CROPS for y in years}:
    stop("a year, place or crop is missing or new")
for cells in (soy, crops):
    for key, c in cells.items():
        check(key, c)
for y in years:
    if soy["2713", "N1", "1", y] != crops["2713", "N1", "1", y]:
        stop(f"the two downloads disagree on soy in {y}")
    for what in ("planted", "harvested", "tonnes"):
        brazil = soy["2713", "N1", "1", y][what]
        if brazil is None:
            if what == "planted" and y < FIRST_PLANTED:
                continue
            stop(f"no {what} for Brazil in {y}")
        by_state = {s: soy["2713", "N3", s, y][what] or 0 for s in STATES}
        for r in REGIONS:
            if sum(v for s, v in by_state.items() if s[0] == r) != (soy["2713", "N2", r, y][what] or 0):
                stop(f"{what} {y}: states don't add up to {REGIONS[r]}")
        if sum(by_state.values()) != brazil:
            stop(f"{what} {y}: states don't add up to Brazil")


def values(c, year):
    v = ["" if c[k] is None else c[k] for k in ("planted", "harvested", "tonnes")]
    return v + ["" if c["yield"] is None else f"{c['yield'] / 1000:.3f}", "true" if year == last else "false"]


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


MEASURES = ["planted_ha", "harvested_ha", "production_t", "yield_t_per_ha", "preliminary"]
write("brazil.csv", ["year"] + MEASURES, [[y] + values(soy["2713", "N1", "1", y], y) for y in years])
order = sorted(STATES, key=lambda s: STATES[s])
write("states.csv", ["state", "state_code", "region", "year"] + MEASURES,
      [[STATES[s], s, REGIONS[s[0]], y] + values(soy["2713", "N3", s, y], y)
       for s in order for y in years if y >= STARTS.get(s, FIRST)])
write("crops.csv", ["crop", "year"] + MEASURES,
      [[CROPS[c][1], y] + values(crops[c, "N1", "1", y], y) for c in CROPS for y in years])


def planted(s, y):
    v = soy["2713", "N3", s, y]["planted"]
    return stop(f"no planted area for {STATES[s]} in {y}") if v is None else v


totals = {y: soy["2713", "N1", "1", y]["planted"] for y in (THEN, last)}
write("states-summary.csv", ["state", "region", f"planted_{THEN}_ha", "latest_year", "planted_latest_ha", "change_ha",
                             f"share_{THEN}_percent", "share_latest_percent"],
      [[STATES[s], REGIONS[s[0]], planted(s, THEN), last, planted(s, last), planted(s, last) - planted(s, THEN),
        f"{100 * planted(s, THEN) / totals[THEN]:.2f}", f"{100 * planted(s, last) / totals[last]:.2f}"]
       for s in sorted(STATES, key=lambda s: (-planted(s, last), -planted(s, THEN), STATES[s]))])
print(f"{FIRST}-{last}; states add up to their regions and to Brazil in every year")
