import re
import sys

# =========================
# 1. Nettoyage texte
# =========================
def normalize(text):
    return (
        text.lower()
        .replace("\\&", " and ")
        .replace("&", " and ")
        .replace("et al.", "")
        .replace(".", "")
        .replace("’", "")
        .replace("'", "")
        .strip()
    )


# =========================
# 2. Parser BibTeX robuste
# =========================
def parse_bibtex(bib_file):
    entries = []

    with open(bib_file, "r", encoding="utf-8") as f:
        content = f.read()

    raw_entries = re.split(r'@', content)[1:]

    for entry in raw_entries:
        try:
            key = re.search(r'\{([^,]+),', entry).group(1)

            authors = re.search(r'author\s*=\s*\{([^}]+)\}', entry, re.I)
            year = re.search(r'year\s*=\s*\{(\d{4})\}', entry)

            if not authors or not year:
                continue

            authors = authors.group(1)
            year = year.group(1)

            # prendre tous les auteurs
            author_list = [a.strip() for a in authors.split(" and ")]

            # créer signatures possibles
            for a in author_list:
                last = a.split(",")[0]
                entries.append({
                    "key": key,
                    "author": normalize(last),
                    "year": year
                })

        except:
            continue

    return entries


# =========================
# 3. Matching intelligent
# =========================
def find_key(author_text, year, bib_list):
    author_text = normalize(author_text)

    for entry in bib_list:
        if entry["year"] != year:
            continue

        # match flexible (contient ou inverse)
        if entry["author"] in author_text or author_text in entry["author"]:
            return entry["key"]

    return None


# =========================
# 4. Citations parenthétiques
# =========================
def replace_parenthetical(text, bib_list):
    pattern = re.compile(r'\(([^()]+)\)')

    def repl(match):
        content = match.group(1)

        parts = [p.strip() for p in content.split(";")]
        keys = []

        for part in parts:
            m = re.match(r'(.+?),\s*(\d{4})', part)

            if m:
                author = m.group(1)
                year = m.group(2)

                key = find_key(author, year, bib_list)

                if key:
                    keys.append(key)
                else:
                    print(f"⚠️ Non trouvé: {author}, {year}")
                    return match.group(0)

        if keys:
            return f"\\citep{{{','.join(keys)}}}"

        return match.group(0)

    return pattern.sub(repl, text)


# =========================
# 5. Citations narratives
# =========================
def replace_narrative(text, bib_list):
    pattern = re.compile(r'([A-ZÀ-ÖØ-öø-ÿ][A-Za-zÀ-ÖØ-öø-ÿ\-\s&\.]+)\s*\((\d{4})\)')

    def repl(match):
        author = match.group(1)
        year = match.group(2)

        key = find_key(author, year, bib_list)

        if key:
            return f"\\citet{{{key}}}"
        else:
            print(f"⚠️ Non trouvé (narratif): {author}, {year}")
            return match.group(0)

    return pattern.sub(repl, text)


# =========================
# 6. Pipeline
# =========================
def process(tex_file, bib_file, output_file):
    bib_list = parse_bibtex(bib_file)

    with open(tex_file, "r", encoding="utf-8") as f:
        text = f.read()

    text = replace_parenthetical(text, bib_list)
    text = replace_narrative(text, bib_list)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)

    print("✅ Conversion terminée")


# =========================
# 7. CLI
# =========================
if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: py convert_citation.py input.tex refs.bib output.tex")
    else:
        process(sys.argv[1], sys.argv[2], sys.argv[3])