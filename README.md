# omniscience-nano

Generador de la **cartera de hipótesis nano** (NANO-01…NANO-10) del proyecto OMNISCIENCE y de pares LoRA asociados.

## Autoría

- **Autor:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España
- **ORCID:** [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963)
- Con asistencia de inteligencia artificial
- Sin afiliaciones institucionales

## Estado (honesto)

- El script **solo escribe** la cartera (JSON/Markdown) y pares LoRA.
- **No ejecuta** cálculos MatterSim/MACE/GPAW ni valida hipótesis.
- Las hipótesis están etiquetadas E0/E1 en el propio generador: sin cálculo ejecutado.
- `ejemplos/` contiene una salida de ejemplo regenerable con `python3 build_nano.py`.

## Contenido

| Ruta | Qué hace |
|---|---|
| `build_nano.py` | Genera `nano/cartera_nano.json`, `.md` y `lora_pares_nano_fusion.jsonl` bajo `OMNISCIENCE_DATA` |
| `ejemplos/` | Salida de ejemplo (cartera + pares) |
| `data/omniscience/README.md` | Datos opcionales (`evidence_register.csv`, `log_avances.md`) |

## Uso

```bash
python3 build_nano.py
# escribe en data/omniscience/nano/ (o en $OMNISCIENCE_DATA/nano/)
```

## Licencia

Código: MIT (ver `LICENSE`). Documentación y cartera: CC BY 4.0 cuando aplique.
