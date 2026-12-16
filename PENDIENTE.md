# Pendiente

## Push a GitHub (para la noche)

- **Estado:** bloqueado por la red corporativa; `github.com:443` no es accesible desde esta máquina.
- **Acción:** ejecutar `git push -u origin main` desde una red con acceso a GitHub.
- **Remoto:** `https://github.com/JhonMercado/tfm-modelo-clasificacion.git` (privado).
- **Condición:** sin CSV reales ni artefactos `.pkl` versionados; el notebook se commitea sin outputs (las versiones antiguas con outputs aún están en el historial).

## Verificación manual en GitHub (después del push)

- Abrir `notebooks/modelo_clasificacion.ipynb` en GitHub y comprobar que **no aparecen salidas** (tablas, `print`s ni gráficos incrustados): las celdas deben verse como `In [ ]`.
- Si GitHub muestra salidas, revisar `.gitattributes` (`*.ipynb filter=nbstripout`) y el filtro `filter.nbstripout.clean` antes de hacer público el repo.
