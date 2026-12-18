# Paper Atlas technical report

Open `main.tex` as the root document. The project contains the three English demonstration figures and the BibTeX entries cited in the text.

## Build

From this directory, run `tectonic main.tex`. Tectonic downloads missing TeX packages on the first run. For a conventional TeX Live installation, use the following sequence.

```sh
xelatex main.tex
bibtex main
xelatex main.tex
xelatex main.tex
```

For Overleaf, upload the source ZIP as a new project and select XeLaTeX.

## Formatting and provenance

The style and bibliography files come from the [official ICLR 2026 template](https://github.com/ICLR/Master-Template/raw/master/iclr2026.zip). The document uses the named author layout and overrides the running header to identify it as a technical report. The template does not imply submission to or acceptance by ICLR.

The report describes [revision a0c0d8f](https://github.com/hezheqiao2022/paper-atlas/tree/a0c0d8f). Figures are illustrative mockups based on a ten-paper reading collection. No source papers or private library records are included.
