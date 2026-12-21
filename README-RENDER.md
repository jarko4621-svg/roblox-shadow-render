# Roblox render cez GitHub Actions (coldframe štýl)

Pripravené 21. 12. 2026 po Jarkovom súhlase s verejným repozitárom.

- `roblox-shadow/` — celý Remotion projekt (VIDEO=05_shadow_town, 600 snímok, 1080×1920, 30 fps, 20 s), bez node_modules.
- Hlas a obrázky domu sú v `roblox-shadow/assets/*.b64` (snapshot push nevie binárne súbory); workflow ich dekóduje do `public/`.
- `.github/workflows/roblox-render.yml` — 20 paralelných jobov po 30 snímok (`--gl=swangle`, `--muted`), stitch job spojí časti, primieša hlas a commitne `output/roblox-shadow-20s.mp4` späť do vetvy `roblox-render`. Trigger: push do vetvy `roblox-render` s cestami `roblox-shadow/**` alebo workflow súbor (commit finálneho MP4 workflow znova nespustí).

## Blokér 21. 12. 2026
GitHub integrácia (účet jezko764-sys) nemá právo zápisu:
- `create_repository` (verejný `roblox-shadow-render`) → 403 Resource not accessible by integration
- `create_branch` v existujúcom verejnom `jezko764-sys/voltix-eshop` → 403

Jarko musí v GitHub App vybrať repozitár pre Muse: https://github.com/apps/meta-muse-ai/installations/new
Ideálne: najprv vytvoriť verejný repozitár `roblox-shadow-render`, potom ho vybrať v appke. Alternatívne vybrať `voltix-eshop` — render pôjde do samostatnej vetvy `roblox-render`, main sa nedotkne.

Po udelení prístupu: vytvoriť vetvu `roblox-render`, snapshot-push tohto adresára (115 textových súborov, ~2,5 MB), workflow sa spustí sám, po dokončení stiahnuť `output/roblox-shadow-20s.mp4` z raw URL, skontrolovať celé video a doručiť ako `workspace/your_files/roblox-shadow-20s.mp4`. Nič neuverejňovať na YouTube.
