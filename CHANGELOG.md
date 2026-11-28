# Cambios

## 0.1.10 (en pruebas)

- **Menú de salidas:** el orden queda `.shortcut (sin firmar)`, JSON, plist y «Todos los formatos» al final (antes «Todos» iba antes de plist). La primera opción pasa de «Solo .shortcut sin firma» a «.shortcut (sin firmar)» (`menu_output_shortcut`; en inglés, `.shortcut (unsigned)`).

## 0.1.9 (en pruebas)

- **Enlace de a-Shell:** el aviso «a-Shell no está instalado» ahora abre **a-Shell mini** en la App Store (`id1543537943`) en lugar de a-Shell (`id1473805438`).

## 0.1.8 (en pruebas)

- **Cantidad de acciones antes de guardar:** el aviso «Atajo sin firmar listo» con «Acciones procesadas: N» sale en cuanto el script devuelve el resultado, antes de pedir el nombre y guardar (antes salía al final). El aviso del modo nativo (enlace de iCloud + solo .shortcut) también sale antes de pedir el nombre. Se quita el segundo «Si Ruta es ashell» que decidía cuál mostrar al final (−3 acciones).
- **Idioma:** la opción de Configuración se llama solo 🌐 Idioma (🌐 Language en inglés). La primera vez ya se instala el idioma, así que ahí no hace falta el texto doble. Solo el selector de la primera ejecución sigue en ambos idiomas.
- **Buscar actualizaciones = atajo + idiomas:** el aviso previo («Buscar actualizaciones»), 🔄 Buscar actualizaciones ahora y su aviso dicen que la revisión cubre el atajo y los idiomas del repositorio. Sobre cómo funciona: cada revisión consulta `version.json` y vuelve a descargar el idioma guardado desde la rama elegida (el español va incrustado, así que sus cambios llegan con una versión nueva del atajo).
- Textos cambiados en `lang/`: `cfg_language`, `menu_check_title`, `menu_check_note`, `cfg_now`, `alert_cfg_now_message`.
- **Acciones:** de 475 a 472.

## 0.1.7 (en pruebas)

- **Actualizar abre Atajos:** al instalar una actualización descargada de GitHub, «Abrir en» ya no usa «App predeterminada»: se abre directamente en la app Atajos (`com.apple.shortcuts`). Comprueba en el editor que la acción diga «Atajos»; si Atajos no acepta el parámetro importado, elígela una vez a mano.
- **Rama en el menú de actualización:** el menú muestra una línea 🌿 `Rama:` con la rama de la que se descargó `version.json` (`main (estable)` o `dev (pruebas)`).
- **Menos textos fijos:** 🌐 Idioma / Language de Configuración y su aviso («Vuelve a abrir el atajo…») pasan a `cfg_language` y `alert_cfg_language_message`. La rama en los menús de Configuración sale traducida (`cfg_branch_main` / `cfg_branch_dev`), no como `main` o `dev` a secas. Quedan fijos solo el selector de idioma y sus avisos, porque aún no hay idioma elegido.
- Claves nuevas en `lang/`: `menu_update_branch`, `cfg_language`, `alert_cfg_language_message`. Hasta que la revisión baje el inglés nuevo, esos textos salen en español.
- **Acciones:** de 471 a 475 (+4: etiqueta de rama y tres textos de idioma).
- `tools/validate.py` comprueba que «Abrir en» use Atajos, que el menú de actualización diga la rama y que no queden textos fijos fuera del selector de idioma.

## 0.1.6 (en pruebas)

- **Menos acciones:** de 512 a 471.
- **Idioma en Configuración:** 🌐 Idioma / Language ya no descarga ni guarda el idioma por su cuenta: deja `idioma` en `pendiente` y avisa de que lo elijas al reabrir el atajo, con el mismo bloque de la primera ejecución (antes había dos copias casi iguales). Si en ese momento falla la descarga del inglés, el idioma queda en `pendiente` y se vuelve a pedir.
- **Salidas:** se quitan las banderas `GenSC`, `GenJSON` y `GenPlist` (tres variables con sus «Si»). Ahora tres coincidencias de texto sobre `Salida` (`shortcut|todos`, `json|todos`, `plist|todos`) deciden qué archivos se guardan.

## 0.1.5 (en pruebas)

- **Configuración en un solo archivo:** `ReShortcutUnsign/config.txt` (JSON de una línea con `version`, `idioma`, `frecuencia`, `aviso`, `rama`, `ashell` y `revision`) reemplaza a `version.txt`, `idioma.txt`, `frecuencia.txt`, `aviso.txt`, `rama.txt`, `ashell.txt` y `ultima_revision.txt`. Cada cambio guarda el archivo completo, así que ya no hace falta leer archivos por separado ni valores por defecto por clave.
- **Cambio de versión:** se compara la `version` guardada en `config.txt` con la del atajo; si no coincide (o el archivo no existe, como al venir de la 0.1.4), se crea con los valores por defecto y se vuelve a pedir el idioma. Los archivos sueltos de la 0.1.4 ya no se usan y se pueden borrar.
- **Menos acciones:** de 550 a 512. Restablecer (por cambio de versión o desde Configuración) pasa a texto + guardar; cambiar de rama, poner la frecuencia en manual y buscar ahora ya no guardan la marca de revisión por separado.
- Los valores de frecuencia, aviso y a-Shell pasan por una acción de Texto antes de guardarse en su variable: si salen directo del diccionario, Atajos marca «Elige un valor para cada parámetro» en los «Si … es».
- `version.json`: se quitan `build` y `lang`, que el atajo no leía. Quedan `version`, `url` y `notes`.
- `tools/validate.py` revisa la plantilla de `config.txt` (siete claves, JSON válido, valores por defecto) y que no queden archivos sueltos de configuración.

## 0.1.4 (en pruebas)

- **Todo el atajo en `shortcut/`:** `version.json` y `lang/` pasan a `shortcut/version.json` y `shortcut/lang/`, junto al `.shortcut` firmado. El atajo consulta `<rama>/shortcut/version.json` y `<rama>/shortcut/lang/<código>.json`. Los atajos 0.1.3 o anteriores buscaban en la raíz y ya no encontrarán `version.json`.

## 0.1.3 (en pruebas)

- **Idioma dentro de Configuración:** `🌐 Idioma / Language` sale del menú principal y pasa a ⚙️ Configuración.
- **Primera ejecución:** el atajo pide el idioma. Si eliges English (que se descarga), muestra antes un aviso en inglés: requiere internet.
- **Cambio de versión:** el atajo guarda su versión en `ReShortcutUnsign/version.txt`; si la instalada es distinta de la guardada (o no hay archivo), restablece idioma, frecuencia, aviso, rama, a-Shell y última revisión, como si el atajo nunca hubiera existido, y vuelve a pedir el idioma.
- **Rama:** nueva opción 🌿 Rama de actualizaciones en Configuración (`main` o `dev`, se guarda en `rama.txt`). Reemplaza la acción de texto `Canal`, que estaba fija en `dev`: la revisión de `version.json`, los idiomas y la actualización usan la rama elegida. Por defecto `main`. Al cambiar de rama se fuerza una revisión la próxima vez que abras el atajo.
- **Frecuencia por defecto:** ahora es semanal (antes diaria). El valor `diaria` sigue disponible.
- Se quita 🐚 **Verificar a-Shell otra vez** de Configuración (el restablecimiento sigue haciendo que vuelva a preguntar).
- Se quitan los avisos «Modo a-Shell» y «Modo nativo»; el aviso final ya no menciona el modo.
- El ícono de a-Shell (🐚) pasa a 💻 (terminal).
- Textos de menú más claros: «Frecuencia de actualización», «Avisar antes de buscar actualizaciones», «Buscar actualización ahora», «Rama de actualizaciones»; el menú de Configuración ahora muestra frecuencia, aviso y rama con su valor actual (antes mostraba «Buscar actualizaciones» pegado a la frecuencia). Salidas: «Solo .shortcut sin firma», «Todos los formatos».
- `lang/`: claves nuevas (`cfg_branch*`, `alert_cfg_branch_message`) y se quitan las que ya no se usan (`cfg_title`, `cfg_ashell`, `alert_cfg_ashell_message`, `alert_ashell_*`, `alert_native_*`). Los packs pasan a la revisión 5. Hasta que la revisión baje el inglés nuevo, los textos que falten salen en español.

## 0.1.2 (en pruebas)

- Aviso antes de buscar actualización: cuando toca revisar (según la frecuencia), el atajo muestra un menú con `RSU vX.Y.Z`, la frecuencia y una nota («Requiere internet. Si falla, se volverá a preguntar la próxima vez que abras el atajo») con dos opciones: 🔄 Revisar ahora o ⏩ Omitir. Con Omitir no se consulta nada y no vuelve a preguntar hasta el siguiente periodo. Con Revisar ahora se consulta `version.json` y, si hay una versión distinta, sale el menú de actualización de siempre.
- La marca de la última revisión (`ultima_revision.txt`) ahora se guarda **después** de descargar `version.json`: si no hay internet o falla la descarga, no se marca y se vuelve a preguntar la próxima vez que abras el atajo (en 0.1.1 se marcaba antes de consultar). Con el aviso desactivado se mantiene el comportamiento anterior (marca antes de consultar, para no mostrar un error cada vez que abras el atajo sin internet).
- Configuración reorganizada en dos niveles (⚙️ Configuración, al abrir el atajo sin entrada): ⏱️ Frecuencia (cada día, cada semana, cada mes o solo manual), 🔔 Aviso antes de buscar (activado por defecto; se guarda en `ReShortcutUnsign/aviso.txt` como `si` o `no`), 🔄 Buscar ahora, 🐚 Verificar a-Shell otra vez (borra la respuesta guardada en `ashell.txt` y vuelve a preguntar; antes había que borrar el archivo a mano) y ♻️ Restablecer configuración (frecuencia cada día, aviso activado y a-Shell por verificar; no cambia el idioma, y pide confirmación). El menú de configuración muestra la frecuencia y el aviso actuales.
- El menú principal ahora dice `RSU vX.Y.Z` (la versión sale de la misma variable que usa la revisión de actualizaciones).
- Textos nuevos en `lang/` (`menu_check_*`, `cfg_freq`, `cfg_notice`, `cfg_on`, `cfg_off`, `cfg_ashell`, `cfg_reset`, `alert_cfg_ashell_message`, `alert_cfg_reset_*`). Los packs pasan a la revisión 4. Hasta que la revisión baje el inglés nuevo, los textos que falten salen en español.

## 0.1.1 (en pruebas)

- Aviso de a-Shell: antes del modo a-Shell (todo menos enlace de iCloud + solo .shortcut) el atajo pregunta una vez si a-Shell está instalado. Atajos no puede detectar apps instaladas ni capturar el error de una acción de otra app, así que la respuesta se guarda en `ReShortcutUnsign/ashell.txt`. Con «No, instalar» muestra un aviso y, al pulsar OK, abre a-Shell en la App Store y termina; con «Sí» sigue y no vuelve a preguntar. Para volver a preguntar, borra `ashell.txt`.
- Menú de actualización con título, `Instalada:`, `Nueva:` y las notas en el idioma elegido, con ⬇️ Instalar y ⏩ Omitir. La revisión ahora salta **al abrir el atajo** (antes era al terminar), antes de procesar la entrada y con la frecuencia configurada (ver abajo); si instalas, el atajo termina para no seguir procesando mientras se actualiza, y si omites continúa normal. Si no hay internet justo cuando toca revisar, Atajos muestra un error esa vez (la marca se guarda antes de consultar) y se reintenta en el siguiente periodo; con ⏸️ Solo manual no ocurre; instalar abre el enlace de iCloud o descarga el `.shortcut` de GitHub como antes. El script va incrustado en el atajo, así que no hay una actualización de script aparte.
- Configuración: al abrir el atajo sin entrada hay una opción ⚙️ Configuración para elegir cada cuánto se buscan actualizaciones: cada día (por defecto, como hasta ahora), cada semana, cada mes o solo manual. También hay 🔄 Buscar ahora (la búsqueda se hace la próxima vez que abras el atajo). La frecuencia se guarda en `ReShortcutUnsign/frecuencia.txt` y la última revisión en `ultima_revision.txt` (ahora guarda el periodo: `2026-11-28`, `2026-48`, `2026-11` o `manual`).
- Textos nuevos en `lang/` (`menu_update_installed`, `menu_update_new`, `menu_ashell_*`, `alert_ashell_missing_*`, `menu_source_config`, `cfg_*`, `alert_cfg_*`) y nuevos `menu_update_title`, `menu_update_now`, `menu_update_later`. Los packs pasan a la revisión 3. Hasta que la revisión diaria baje el inglés nuevo, los textos que falten salen en español.

## 0.1.0 (en pruebas)

- Corrige la condición de actualización que Atajos marcaba como incompleta («Elige un valor para cada parámetro»): la versión remota pasa por una acción de Texto y se compara con la instalada con una coincidencia de texto (`remota|instalada`), el mismo método que la revisión diaria. Si no coinciden, ofrece actualizar; si son iguales, no avisa.

## 0.0.9 (en pruebas)

- Corrige la detección de actualizaciones: avisaba siempre porque comparaba el `build` remoto con un número fijo. Ahora compara la `version` de `version.json` con la instalada y solo ofrece actualizar si es **distinta** (también si la remota es menor).

## 0.0.8 (en pruebas)

- Menús, preguntas y alertas con emojis como iconos. El emoji va fijo en el atajo, delante del texto traducido, así que `lang/es.json` y `lang/en.json` quedan sin emojis y no hay que volver a subir los idiomas.
- Selector de idioma con 🌐, 🇪🇸 y 🇬🇧.
- Corrige «No se pudo abrir el archivo idioma.txt» en la primera ejecución: antes de leer el idioma el atajo crea la carpeta `ReShortcutUnsign/lang` (guarda `carpeta.txt`), porque sin la carpeta Atajos daba error aunque «Error si no se encuentra» estuviera desactivado.

## 0.0.7 (en pruebas)

- El atajo se llama ReShortcut-Unsign (antes ReShortcut Unsign) y su fuente en `src/` pasa de JSON a plist: `src/ReShortcut-Unsign.plist`.
- Idioma: el pack se guarda como texto en `ReShortcutUnsign/lang/<código>.txt` (igual que `idioma.txt`) y se lee de ahí, porque Atajos fuerza `.txt` al guardar texto y el `.json` no se encontraba. El contenido sigue siendo JSON.
- Actualizar: con un enlace de GitHub descarga el `.shortcut` firmado (Obtener contenido de URL) y lo abre con Abrir archivo (antes Abrir URL); `shortcuts://import-workflow` no funcionó en las pruebas. Los enlaces de iCloud se abren igual que antes.

## 0.0.6 (en pruebas)

- La revisión diaria vuelve a descargar el idioma guardado (por ejemplo `en`) y lo reemplaza si la descarga es válida.

## 0.0.5 (en pruebas)

- Menús, preguntas y avisos pasan a claves de `lang/*.json` (español e inglés).
- Las notas de la versión se muestran en el idioma elegido.
- Corrige la versión del comentario inicial del atajo.

## 0.0.4 (en pruebas)

- La actualización acepta, además de iCloud, un enlace directo al `.shortcut` firmado en GitHub (se abre con `shortcuts://import-workflow`).

## 0.0.3 (en pruebas)

- Prototipo de idiomas: menú de salida en español o inglés.
- Opción **Idioma / Language** al abrir el atajo.

## 0.0.2 (en pruebas)

- Revisión de actualizaciones al terminar, una vez al día.
- `version.json` con versión, build, enlace y notas.

## 0.0.1 (en pruebas)

- Nuevo nombre: ReShortcut Unsign (antes ShortcutSimpleTool).
- Detección de JSON y plist por contenido, no solo por el nombre.
- Acepta más tipos de entrada desde Compartir.
- Un JSON o plist con enlaces de iCloud dentro se trata como archivo.
- Menú propio para un `.shortcut` sin firma.
