"""Download the three sources of this analysis into data/.

1. El Recodo (https://www.el-recodo.com), a tango discography. Each recording has a page with its orchestra,
   singer, lyricist and recording date, and for many songs the lyrics. GitHub user gefero shared a scrape of 13,300
   of these pages in 2019: https://github.com/gefero/tango_scrap
2. Todo Tango (https://www.todotango.com), a tango encyclopedia, from the same repository: 10,056 song pages with
   the lyricist, the composer, the year and, for many, the lyrics.
3. A list of lunfardo words from Wiktionary, the free dictionary: the entries in its category ES:Lunfardo whose
   first sense is marked as lunfardo, each with the head word of that sense's definition when it names one, such as
   dinero for vento. Wiktionary changes, so a later download can differ slightly from the list used here (319
   words, 136 of them with a head word, on 29 November 2026). Text from Wiktionary is available under CC BY-SA 4.0.

The two scrapes come from the commit that added them and are checked against their SHA-256. The lyrics are
copyrighted, so this repository doesn't include them: the analysis counts their words and shows only statistics,
single words and song titles.

Usage: python get_data.py   (standard library only; about a minute)
"""

import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

DATA = Path(__file__).parent / "data"
REPO = "https://raw.githubusercontent.com/gefero/tango_scrap/40e09d4ab62e64e610a8bd2d4a6fa0273bf7a0af/Data/"
SCRAPES = {
    "el_recodo.csv": ("El_Recodo_letras.csv", "3d7aba00b91acb9ab7f8d33b9a10566efb75385ee503f292076d1bd192f3f7de"),
    "todo_tango.csv": ("Todo_Tango_letras_final.csv", "016ac07e8311717cc0541b887257ea39c31d6a75874cbf2ab580c14e809e4f76"),
}
WIKTIONARY = "https://es.wiktionary.org/w/api.php"
HEADERS = {"User-Agent": "tango-lyrics-analysis/1.0 (research script)"}


def get(url, tries=5):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=120) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code != 429 or attempt == tries - 1:
                raise
            time.sleep(15 * (attempt + 1))  # Wiktionary limits the request rate


def wiktionary(**params):
    return json.loads(get(WIKTIONARY + "?" + urllib.parse.urlencode({**params, "format": "json"})))


def first_sense(wikitext):
    start = wikitext.find("{{lengua|es}}")
    if start < 0:
        return ""
    following = re.search(r"\n== *\{\{lengua\|", wikitext[start + 5:])
    spanish = wikitext[start:start + 5 + following.start()] if following else wikitext[start:]
    senses = re.split(r"\n;\d+[^:\n]*:", spanish)[1:]
    return senses[0] if senses else ""


def head_word(sense):  # the word a definition starts from, as in "{{plm|dinero}}, en especial en efectivo"
    found = re.search(r"\{\{plm\|([^}|]+)", sense.split("\n")[0])
    return found.group(1).strip().lower() if found else ""


def lunfardo_words():
    titles, more = [], {}
    while True:
        page = wiktionary(action="query", list="categorymembers", cmtitle="Categoría:ES:Lunfardo", cmlimit="500",
                          cmnamespace="0", **more)
        titles += [m["title"] for m in page["query"]["categorymembers"]]
        if "continue" not in page:
            break
        more = {"cmcontinue": page["continue"]["cmcontinue"]}
    single = [t for t in titles if " " not in t]
    words = []
    for i in range(0, len(single), 50):
        pages = wiktionary(action="query", prop="revisions", rvprop="content", rvslots="main",
                           titles="|".join(single[i:i + 50]))["query"]["pages"].values()
        for p in pages:
            sense = first_sense(p["revisions"][0]["slots"]["main"]["*"]) if "revisions" in p else ""
            if "lunfardo" in sense.lower():
                words.append((p["title"], head_word(sense)))
        time.sleep(3)
    return sorted(words)


def main():
    DATA.mkdir(exist_ok=True)
    for target, (name, sha256) in SCRAPES.items():
        content = get(REPO + name)
        if hashlib.sha256(content).hexdigest() != sha256:
            raise SystemExit(f"{name} differs from the file this analysis used.")
        (DATA / target).write_bytes(content)
        print(f"{target}: {len(content) / 1e6:.1f} MB")
    words = lunfardo_words()
    (DATA / "lunfardo.csv").write_text("word,meaning\n" + "".join(f"{w},{m}\n" for w, m in words))
    print(f"lunfardo.csv: {len(words)} words, {sum(bool(m) for _, m in words)} with a head word")


if __name__ == "__main__":
    main()
