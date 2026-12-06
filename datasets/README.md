# Datasets

Synthetic experiences and evaluation tasks. Never real memory: no
`~/.mnemos/` store, no person's conversations (`AGENTS.md` §7).

Each dataset is a folder with a `README.md` stating: what it is, how it was
generated (the generator lives here or in `experiments/`, with its seed), its
checksum, and which experiments use it. Large files go in an archive
referenced by checksum.

The first need is E-001's environment: rules, relations and problems a model
cannot answer from pretraining, with latent structure that can be held out.
