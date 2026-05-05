# 📚 LaTeX Citation Converter (BibTeX → \citep / \citet)

## 🧠 Overview

This project is a Python script that automatically converts citation formats in a LaTeX document into proper BibTeX-based commands (`\citep{}` and `\citet{}`).

It parses a `.bib` file, matches authors and years, and replaces in-text citations in a `.tex` file with the corresponding BibTeX keys.

---

## ⚙️ Features

- 📌 Automatic citation conversion:
  - `(Author, 2020)` → `\citep{key}`
  - `Author (2020)` → `\citet{key}`
- 📚 BibTeX file parsing (`.bib`)
- 👥 Multi-author support (`author1 and author2`)
- 🔍 Flexible matching (author + year)
- 🧹 Text normalization:
  - lowercase conversion
  - punctuation cleanup
  - removal of “et al.”
  - normalization of special characters
- ⚠️ Warnings for unmatched citations

---

## 📦 Requirements

No external dependencies required.

Built using Python standard library:
- `re`
- `sys`

---

## 🚀 Usage

### Command line

```bash
python convert_citation.py input.tex references.bib output.tex
