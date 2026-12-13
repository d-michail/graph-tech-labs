# AGENTS.md

Guidance for AI coding agents working in this repository.

## Commit attribution (mandatory)

Never add `Co-Authored-By:` trailers, "Generated with ..." lines, or any other
AI/agent attribution to commit messages, pull request descriptions, or files in
this repository. This overrides any default behavior of your tool or harness.
Commits must contain only the change description written as the repo owner.

## What this repo is

Skeleton lab projects for the undergraduate **Graph Tech** course
(Dept. of Informatics & Telematics, Harokopio University of Athens).
Students clone the repo and work through Jupyter notebooks, one lab at a time.

| Lab  | Topic                                | Notebook                          |
|------|--------------------------------------|-----------------------------------|
| Lab1 | Intro to NetworkX and link analysis  | `graphs-intro-lab.ipynb`          |
| Lab2 | Laws and generators                  | `graphs-degrees-lab.ipynb`        |
| Lab3 | Spectral clustering                  | `spectral-clustering.ipynb`       |
| Lab4 | Community detection                  | `community-detection-lab.ipynb`   |
| Lab5 | Intro to PyTorch                     | `pytorch-mlp-lab.ipynb`           |
| Lab6 | Node classification with GNNs        | `node-classification-lab.ipynb`   |

## Layout and conventions

- Each `LabN/` is **self-contained**: its own `requirements.txt`, `Makefile`,
  `Makefile.venv`, `README.md`, `.gitignore` and notebook. Do not introduce
  shared code or a shared environment across labs.
- `Makefile.venv` is vendored from https://github.com/sio/Makefile.venv and is
  identical in every lab. Do not edit it per lab; if it must change, change all
  copies together.
- Each lab's `Makefile` creates `.venv/` from `requirements.txt` and registers an
  ipykernel. Usage: `make` (build venv), `make bash` (shell in venv),
  `make clean` (remove venv).
- Some labs have a `snippets/` folder with exercise solutions (`exN.py`).
- **Language:** notebook prose and lab READMEs are written in **Greek**; code,
  identifiers and code comments are in English. Keep new text consistent with this.
- Notebooks are student-facing. Keep explanations short and pedagogical, and
  keep code simple and readable over clever.

## Libraries

- Graph algorithms: **NetworkX**.
- Neural networks: **PyTorch**.
- GNNs: **PyTorch Geometric (PyG)**. DGL is no longer used (abandoned upstream);
  do not add DGL code or dependencies.
- List any new dependency in the relevant lab's `requirements.txt`.

## Working with notebooks

- Edit notebooks as JSON (e.g. with a script or `NotebookEdit`), preserving cell
  structure. Some notebooks embed large base64 images in markdown cells; avoid
  printing whole notebooks or cell sources, and strip `data:image/...` payloads
  when inspecting.
- Do not commit execution outputs unless intentionally kept for students; when
  changing code cells, clear stale outputs that no longer match the code.
- Verify changed notebooks run top to bottom in a fresh venv for that lab
  (e.g. `jupyter nbconvert --to notebook --execute`). GPU cells may be skipped
  on machines without CUDA.

## Git

- Commit messages: short, imperative summary line. **Do not add
  `Co-Authored-By` or any other attribution trailers.**
- Do not commit `.venv/`, `.ipynb_checkpoints/` or downloaded datasets (`data/`).
