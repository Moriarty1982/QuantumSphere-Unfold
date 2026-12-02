FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

# Only the TeX packages the builds actually load (measured 2026-12-02 by tracing
# every file pdflatex/latexmk opened while building the Companion (full edition,
# preview and research candidate, also historical), the QAM paper and the physics
# paper). Dropped as unused: texlive-science (with texlive-lang-greek),
# texlive-bibtex-extra, texlive-extra-utils (with texlive-luatex) and ghostscript.
# texlive-latex-extra is still needed (datetime2, enumitem, fvextra, upquote),
# texlive-plain-generic for tracklang (needed by datetime2; Debian does not pull it in).
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
    ca-certificates \
    git \
    latexmk \
    lmodern \
    poppler-utils \
    python3 \
    python3-venv \
    texlive-fonts-recommended \
    texlive-latex-base \
    texlive-latex-extra \
    texlive-latex-recommended \
    texlive-pictures \
    texlive-plain-generic \
    zip \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /work
