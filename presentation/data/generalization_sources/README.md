# MIRAGE source illustrations

Two unmodified MIRAGE PNGs were retrieved on 18 November 2026 from the public
`visualanom/mirage_mvtec_visa` Hugging Face dataset. `provenance.json` records
URLs, hashes and the exact local tracking-CSV descriptions.

- Transistor `general_0008.png`: Exploded Package (retained for provenance;
  replaced on the current slide by the local cable Melted Insulation example).
- Tile `general_0002.png`: Deep Scratches.

The hazelnut Surface Abrasions example is already stored in
`resources/results/distillation/hazelnut__surface_abrasions/mirage.png`.

These illustrate the training defect concepts. They were not reference inputs
to the displayed target generations, and are not asserted to be the particular
teacher sample causally responsible for a given output. The source-to-output
arrow communicates concept transfer. The clean target and instruction are the
actual model inputs. Heatmaps compare the clean target with its output, not
with these source photos. The build uses local files and needs no network.
