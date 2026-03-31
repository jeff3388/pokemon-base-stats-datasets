# Contributing

## Adding Pokémon to the Dataset

1. Fork this repository.
2. Edit `data/gen9_vgc_notable.csv` following the existing schema.
3. Run `python scripts/validate_stats.py` — it must pass with 0 errors before submitting.
4. Submit a PR with source reference (Bulbapedia or PokeAPI).

**Schema:**
```
dex,name,form,type1,type2,hp,atk,def,spa,spd,spe,bst,gen,vgc_relevant
```
- `type2`: leave empty if single-type
- `bst`: must equal sum of six stats (validator enforces this)
- `vgc_relevant`: TRUE if commonly seen in VGC formats, FALSE otherwise
- `form`: use `Base` for standard form; use official form name otherwise (e.g., `Rapid-Strike`, `Crowned`)

## Reporting Data Errors

Open an Issue titled `Data error: [Pokémon name]` and include:
- The incorrect field and value
- The correct value with source URL

## Adding New Data Files

Propose new files (e.g., `data/gen8_vgc_notable.csv`, `data/speed_tiers_lvl50.csv`) via an Issue first so we can agree on schema before implementation.

## Validation

Always run before submitting:
```bash
python scripts/validate_stats.py
```
