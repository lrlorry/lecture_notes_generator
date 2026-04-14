#!/usr/bin/env bash
set -e
latexmk -xelatex representation_geometry.tex
latexmk -xelatex modern_retrieval.tex
latexmk -xelatex sequential_decision.tex
latexmk -xelatex llm_rag_systems.tex
echo "Built all four AI Stack books."
