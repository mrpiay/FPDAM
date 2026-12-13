# FPDAM · Apuntes, actividades y proyectos del CFGS DAM

Materiales de cuatro módulos del ciclo formativo de grado superior **Desarrollo de Aplicaciones Multiplataforma (DAM)**, organizados por evaluación, semana y unidad: el plan semanal, las actividades, los apuntes, el proyecto valora de cada módulo, los cuestionarios y un modelo de cada examen.

**Consúltalo en la web:** [mrpiay.github.io/FPDAM](https://mrpiay.github.io/FPDAM/)

| Curso | Módulo |
|---|---|
| 1º | SI · Sistemas informáticos |
| 1º | PROG · Programación |
| 2º | DI · Desarrollo de interfaces |
| 2º | PMDM · Programación multimedia y dispositivos móviles |

## Cómo se publica

El contenido está en `docs/`, en Markdown, y `mkdocs.yml` define el menú y el tema (Material for MkDocs). Con cada *push* a `main`, el flujo de GitHub Actions [`.github/workflows/pages.yml`](.github/workflows/pages.yml) genera la web con `mkdocs build --strict`, que falla si hay un enlace roto, y la publica en GitHub Pages.

Para verla en local:

```bash
pip install "mkdocs-material==9.8.0" "mkdocs==1.6.1"
mkdocs serve
```

## Licencia

[CC BY-NC-SA 4.0](LICENSE).
