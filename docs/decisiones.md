# Registro de decisiones

[← README](../README.md) · [Metodología](metodologia.md) · [Validación](validacion.md)

Formato: fecha · qué se decide · por qué · alternativas descartadas. Las consultas al usuario se marcan con **[consulta]**.

---

### 2026-12-01 · Entorno: uv y Python 3.11

- **Qué:** entorno virtual `.venv` con uv y CPython 3.11.15. `requirements.txt` con versiones mínimas y `requirements.lock` con las exactas.
- **Por qué:** el Python del sistema era el 3.9.6 y el proyecto pide 3.11 o superior. uv ya estaba instalado.
- **Descartado:** `venv` con el Python del sistema (versión insuficiente).

### 2026-12-01 · Los microdatos no se versionan

- **Qué:** `.gitignore` excluye `data/raw/**` y `data/interim/**`. Solo se versionan los `.gitkeep`. Se guardan sumas SHA-256 en local para dejar constancia de la edición usada.
- **Por qué:** las licencias de ESS (CC BY-NC-SA, que recomienda no redistribuir y enlazar al portal), CIS y GESIS. Además, el tamaño (más de 500 MB de `.sav`).

### 2026-12-01 · Descarga de los datos por Claude desde el navegador de la app **[consulta]**

- **Qué:** el usuario inicia sesión en cada portal y Claude localiza los ficheros. Antes de cada descarga, Claude pide permiso indicando nombre, origen y tamaño.
- **Por qué:** los portales exigen cuenta. Claude no crea cuentas, no escribe contraseñas ni rellena formularios con datos personales.

### 2026-12-01 · ESS: ficheros integrados por ronda en SPSS

- **Qué:** se usan los 11 ficheros integrados (todos los países), más el autocumplimentado de la ronda 10.
- **Por qué:** garantizan todas las variables propias de cada ronda (`iscoco`/`isco08`, `regioaes`/`region`, pesos) y el SPSS conserva las etiquetas.
- **Descartado:** el *Datafile builder* solo con España (más ligero, pero sin garantía de que incluya todas las variables de cada ronda).

### 2026-12-01 · ESS10: se usa el fichero autocumplimentado **[consulta]**

- **Qué:** se descarga `ESS10SCe03_2` (Self-completion, ed. 3.2).
- **Por qué:** España tiene 0 casos en el fichero cara a cara `ESS10e03_3`. Está en el autocumplimentado (2.283 casos).
- **Consecuencia:** ruptura de modo en 2020 (ver [variables.md](variables.md#rupturas-de-serie-ess)).

### 2026-12-01 · ESS6 (2012): hueco de afiliación

- **Qué:** la ronda 6 se excluye de todo cálculo de afiliación para España.
- **Por qué:** `mbtru` está vacía en los 1.889 casos españoles (comprobado también con los perdidos de usuario). El resto de países sí la tienen.
- **Pendiente:** buscar la explicación en la documentación nacional de la ESS6.

### 2026-12-01 · ISSP: no se descarga de GESIS **[consulta]**

- **Qué:** no se aceptan las condiciones de GESIS ni se descargan ZA8797, ZA10000 ni ZA10020.
- **Por qué:** las GESIS Data Usage Terms (vigentes desde el 04-02-2026), §4, dicen: «The use of AI systems for processing the database provided to the user by GESIS is prohibited». Hay excepciones caso por caso a petición del usuario. El usuario ofreció asumir la responsabilidad, pero Claude no procesa datos cuyas condiciones lo prohíben expresamente, porque el sistema de IA que los procesaría sería él mismo.
- **Alternativas abiertas:**
  1. Pedir la excepción a GESIS (redacción del correo pendiente).
  2. Buscar los ficheros ISSP españoles que distribuye el CIS y revisar sus condiciones.
  3. Que el usuario ejecute por su cuenta scripts escritos sin ver los datos.

### 2026-12-01 · CIS: el «3436» no existía como tal; se usa el 3490 **[consulta]**

- **Qué:** se descarta el CIS 3436/3435 y se usa el **CIS 3490 «Participación política»** (diciembre de 2024).
- **Por qué:** el número 3436 salió de una conversación anterior con Claude y el usuario no sabe de dónde viene. El barómetro de enero de 2024 es el **3435** y su cuestionario no tiene pregunta de afiliación. El usuario buscó «sindicato» en el catálogo del CIS y localizó el 3490. Este estudio tiene `ASOCIACIONES_2` («Un sindicato»), `SITLAB`, `RELALAB`, `CCAA` y `PESOCCAA` (comprobado en el cuestionario, la ficha técnica y el `.sav`). Sus condiciones (Ley 37/2007) no restringen el uso de IA.
- **Consecuencia:** las demás cifras de referencia del planteamiento inicial se tratan como **no verificadas** (ver [validacion.md](validacion.md)).
- **Pendiente:** revisar otros resultados de la búsqueda (203) por si hay estudios con la misma batería que permitan agregar casos de la Comunitat Valenciana.

### 2026-12-01 · Universo provisional

- **Qué:** ESS: `pdwrk` = 1, `emplrel` = 1 y 16–64 años. CIS: `SITLAB` = 1, `RELALAB` = 1 y 18–64 años.
- **Por qué:** es la definición del planteamiento («asalariados de 16 a 64»). `pdwrk` excluye a quienes no trabajan, porque `emplrel` también se refiere al último empleo.
- **Descartado (de momento):** `mnactic` = 1 (actividad principal: trabajo remunerado), más restrictivo con estudiantes que trabajan. Se revisará al leer los estudios originales.

### 2026-12-01 · Peso e intervalos

- **Qué:** ESS con `pspwght`. CIS con `PESO` para España y `PESOCCAA` para la Comunitat Valenciana. IC de Wilson con n efectivo de Kish.
- **Por qué:** son los pesos que recomienda cada fuente para estimaciones dentro de un país o de una comunidad. Wilson funciona mejor que Wald con proporciones pequeñas y n reducidos.
- **Descartado (de momento):** errores con diseño complejo (PSU y estratos). Pendiente de valorar.

### 2026-12-01 · Artículo de Martín Artiles descargado **[consulta]**

- **Qué:** se descarga el PDF de acceso abierto desde la revista (revistas.ucm.es, DOI 10.5209/stra.85831) a `docs/referencias/martin_artiles_2023_stra85831.pdf`. El `.gitignore` lo deja fuera del repositorio por derechos de autor.
- **Resultado:** las cifras 11,5 % / 14,4 % y 51 / 27 / 20 / 3 % están en el artículo. El universo de las tasas no está explicitado; la mejor aproximación es asalariados actuales o pasados (11,3 % / 15,9 %). Las variables activas del MCA son distintas de las del planteamiento (ver [metodologia.md](metodologia.md#tipología-mca--ward)).
- **Pendiente:** decidir si la tipología replica las variables del artículo, las del planteamiento o las dos.

### 2026-12-01 · Comunitat Valenciana: dos fuentes por separado

- **Qué:** la ESS (rondas 3–11 sin la 6, agregadas) y el CIS 3490 se presentan por separado, no combinadas.
- **Por qué:** difieren en la pregunta, el modo, el universo y el periodo. La diferencia observada (18,3 % frente a 25,8 %) se documenta en lugar de promediarla.
