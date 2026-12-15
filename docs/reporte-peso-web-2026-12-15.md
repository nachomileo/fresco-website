# Reporte de peso de la web — 15 de diciembre de 2026

## Resultado

| | Antes | Después |
|---|---|---|
| Imágenes publicadas (`public/images`) | 664 MB · 755 archivos | **76 MB · 372 archivos** |
| Imagen más pesada | 9,3 MB | 0,9 MB |
| Imágenes de más de 1 MB | 114 | 0 |
| Carpeta del proyecto en disco | 12 GB | 3,2 GB |

Lo que se publica en Vercel son las imágenes de `public` más el código: ahora unos 80 MB, muy por debajo del límite de 500 MB.

## Qué se retiró

Nada se borró de forma definitiva. Todo se movió a `/Users/brendaranieri/projects/fresco-web-retirado/` (8,1 GB), con las mismas rutas que tenía:

- `fresco_uploads-clean/` (7,8 GB): la copia de seguridad de los medios del WordPress antiguo. No la usa la web.
- 352 imágenes de `public/images` que no aparecen en ninguna página (292 MB). La lista completa está en `fresco-web-retirado/imagenes-retiradas.txt`. Entre ellas hay dos fotos nuevas de *forrajeo-de-setas* (`86877a94….JPG` y `9532be91….JPG`) que aún no estaban enlazadas en ninguna página.
- `output/`, `tmp/` y `scripts/create_dossier_inpulse.py`: el generador del dossier en PDF y sus resultados, que no forman parte de la web.
- Se borraron 32 archivos `.DS_Store` de macOS y la caché de compilación `.next`, que se regenera sola.

## Cómo se optimizaron las imágenes en uso

Se procesaron las 372 imágenes que usa la web: pasaron de 372 MB a 79 MB.

- Redimensionadas a un máximo de 2000 px por el lado largo, sin ampliar las pequeñas.
- JPG recomprimidos con calidad 80 (mozjpeg), conservando el nombre y la extensión para no tener que cambiar rutas ni romper las vistas previas en redes sociales.
- WebP recomprimidos con calidad 80.
- Los 8 PNG (fotos del taller *Criaturas elementales*) pasaron a JPG: de 5,4 MB a 0,6 MB.
- Se aplicó la rotación de cada foto y se quitaron los metadatos EXIF, incluida la ubicación GPS de las fotos de móvil.
- 38 imágenes ya estaban bien comprimidas y se dejaron como estaban.

| Carpeta | Imágenes | Antes | Después |
|---|---|---|---|
| program/derivas materiales | 157 | 181,9 MB | 35,8 MB |
| program/procesos cuatrimestrales | 98 | 141,3 MB | 25,6 MB |
| archive | 79 | 26,4 MB | 12,4 MB |
| home | 16 | 17,6 MB | 3,3 MB |
| program/derivas-sonoras | 10 | 3,0 MB | 0,9 MB |
| resto | 12 | 2,1 MB | 1,3 MB |

## Imágenes rotas que se arreglaron

- *Ese instante de luz*: faltaba `Rayogramas_Taller Ana Paes_Fresca_22.webp`. Se generó a partir del JPEG original.
- *Sirviendo simulaciones*: `LaVida+EsDomingo_def1.jpeg` no cargaba por el «+» del nombre. Se renombró a `LaVida-EsDomingo_def1.jpeg`.

## Cambios en el código

- `src/app/workshop-data.ts`: las 8 rutas `.png` de *Criaturas elementales* ahora apuntan a `.jpg`, y la ruta de `LaVida-EsDomingo_def1.jpeg` se actualizó.

## Verificación

- `next build` y `eslint` terminan sin errores.
- Se levantó la web compilada y se pidieron las 398 imágenes de las 41 páginas del sitemap, incluidas las de vista previa en redes: todas responden correctamente.

## Pendiente

- **Historial de git (2,7 GB):** guarda todas las versiones anteriores de las imágenes pesadas. Para reducirlo hay que reescribir el historial y forzar la subida al repositorio remoto. Es una operación delicada que no se ha hecho.
- **`node_modules` (441 MB):** son las dependencias para trabajar en local. No se publican.
- Los cambios no están confirmados en git todavía.
