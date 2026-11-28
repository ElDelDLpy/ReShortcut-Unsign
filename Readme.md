# ReShortcut-Unsign

Atajo de iOS que quita la firma a un atajo y convierte entre `.shortcut`, JSON y plist (XML).

**Versión:** 0.1.10 (en pruebas)

## Entradas

| Entrada | Qué muestra |
| --- | --- |
| Enlace de iCloud (Compartir) | Menú de salidas |
| `.shortcut` firmado | Menú de salidas |
| `.shortcut` sin firma | Aviso y salidas JSON, plist o todos |
| `.json` o `.plist` | Pregunta si generar el `.shortcut` |
| Abrir el atajo | Elegir enlace o archivo |

## Primera ejecución y cambio de versión

- **Primera ejecución:** el atajo pide el idioma (🇪🇸 Español o 🇬🇧 English). El español va incrustado; el inglés se descarga, así que antes de descargarlo muestra un aviso en inglés: requiere internet. Si la descarga falla, no guarda nada y vuelve a preguntar la próxima vez.
- **Cambio de versión:** el atajo guarda su versión en `Shortcuts/ReShortcutUnsign/config.txt`. Si la versión instalada es distinta de la guardada (al actualizar, al volver a una anterior o si no existe el archivo), restablece toda la configuración como si nunca hubiera existido el atajo (idioma, frecuencia, aviso, rama, a-Shell y última revisión) y vuelve a pedir el idioma.

## Actualizaciones

**La revisión cubre todo lo que el atajo descarga del repositorio**: `shortcut/version.json` (y el `.shortcut` nuevo si lo hay) y el idioma guardado (`shortcut/lang/<código>.json`, que se vuelve a descargar con cada revisión). Al abrir el atajo, y con la frecuencia que elijas (por defecto **cada semana**), avisa antes de buscar: muestra un menú con `RSU` y su versión, la frecuencia y una nota («Requiere internet…») con 🔄 **Revisar ahora** o ⏩ **Omitir**. Con Omitir no consulta nada y no vuelve a preguntar hasta el siguiente periodo. Con Revisar ahora consulta `shortcut/version.json` de la **rama elegida** (por defecto `main`); si la `version` es distinta de la instalada y `url` es un enlace de iCloud o el `.shortcut` firmado de este repo en GitHub, muestra un menú con la versión instalada, la nueva, la **rama de la que viene** y las notas (en tu idioma) y ofrece ⬇️ Instalar u ⏩ Omitir: un enlace de iCloud se abre directamente; un `.shortcut` de GitHub se descarga y se abre **en Atajos** (la acción «Abrir en» apunta a la app Atajos, no a la predeterminada). El periodo de la última revisión se guarda en `config.txt` (clave `revision`) después de descargar `version.json` (si falla, se vuelve a preguntar la próxima vez); usa **⚙️ Configuración → 🔄 Buscar actualización ahora** para forzar otra revisión.

La rama se elige en **⚙️ Configuración → 🌿 Rama de actualizaciones** (`main` estable o `dev` pruebas). Las actualizaciones y los idiomas se descargan de esa rama, así que el `shortcut/version.json` de cada rama debe apuntar a su propio `.shortcut`.

## Configuración

Abre el atajo sin entrada (menú principal, que dice `RSU` y su versión) y elige **⚙️ Configuración**:

| Opción | Qué hace | Clave en `config.txt` |
| --- | --- | --- |
| ⏱️ Frecuencia de actualización | Cada día, cada semana (por defecto), cada mes o solo manual | `frecuencia` |
| 🔔 Avisar antes de buscar actualizaciones | Activado (por defecto) o desactivado. Desactivado busca directo, sin menú | `aviso` (`si` o `no`) |
| 🌿 Rama de actualizaciones | `main` (estable, por defecto) o `dev` (pruebas) | `rama` |
| 🌐 Idioma | Deja el idioma en `pendiente`: al volver a abrir el atajo te lo pide otra vez (Español o English) | `idioma` |
| 🔄 Buscar actualizaciones ahora | Fuerza la revisión (atajo e idiomas) la próxima vez que abras el atajo | `revision` |
| ♻️ Restablecer configuración | Frecuencia cada semana, aviso activado, rama `main` y a-Shell por preguntar (pide confirmación; el idioma no cambia) | las anteriores y `ashell` |

### config.txt

Toda la configuración vive en un solo archivo, `Shortcuts/ReShortcutUnsign/config.txt`, con JSON de una línea:

```
{"version":"0.1.10","idioma":"es","frecuencia":"semanal","aviso":"si","rama":"main","ashell":"pendiente","revision":"pendiente"}
```

Siempre se escribe completo. Si falta o su `version` no coincide con la del atajo, se vuelve a crear con los valores por defecto (idioma `pendiente`). Para empezar de cero, borra el archivo.

## Idiomas

Se traducen menús, preguntas y avisos (español e inglés). El aviso «Acciones procesadas: N» sale en cuanto el script devuelve la cantidad, antes de pedir el nombre y guardar. El selector de idioma, el aviso de error de descarga y los avisos de ese primer paso (aún sin idioma elegido) van siempre fijos en ambos idiomas; el resto de textos visibles sale de `shortcut/lang/*.json`, incluida la opción 🌐 Idioma de Configuración (clave `cfg_language`) y la rama (`main (estable)` / `dev (pruebas)`). El idioma se pide la primera vez y se cambia en **⚙️ Configuración → 🌐 Idioma**. El español va incrustado desde `shortcut/lang/es.json`; el inglés se descarga de la rama elegida y se guarda como texto en `Shortcuts/ReShortcutUnsign/lang/en.txt` (Atajos fuerza `.txt` al guardar texto; el contenido sigue siendo JSON). El idioma guardado se vuelve a descargar con la revisión de actualizaciones, así que se actualiza sin tener que elegirlo otra vez; si la descarga falla, se queda el anterior. Las claves no llevan puntos, porque Atajos los interpreta como rutas.

## Instalación

1. Instala [a-Shell](https://holzschu.github.io/a-Shell_iOS/) (ver Requisitos).
2. Desde el iPhone, descarga `shortcut/ReShortcut-Unsign.shortcut` de este repo y ábrelo con Atajos.
3. La primera vez, Atajos pedirá permisos; acéptalos.

## Requisitos

[a-Shell](https://holzschu.github.io/a-Shell_iOS/) para procesar archivos. Con un enlace de iCloud y salida *Solo .shortcut* no se usa.

Antes de usar a-Shell, el atajo pregunta una vez si lo tienes instalado (Atajos no puede detectarlo) y lo recuerda en `config.txt` (clave `ashell`). Si contestas que no, avisa y abre a-Shell mini en la App Store. Para que vuelva a preguntar, usa **⚙️ Configuración → ♻️ Restablecer configuración** .

## Estructura del repositorio

Todo lo que el atajo necesita vive en `shortcut/` de cada rama (la URL siempre es `<rama>/shortcut/...`):

```
shortcut/
  ReShortcut-Unsign.shortcut   atajo firmado
  version.json                 versión, build, url y notas
  lang/es.json, lang/en.json   idiomas
backups/
  <versión>/shortcut/...       copia de cada versión publicada anterior
```

Cada vez que se publica una versión nueva en `main`, la anterior se guarda en `backups/<versión>/` con los mismos archivos. Para instalar una versión anterior, descarga su `.shortcut` de esa carpeta.

## Licencia

Sin licencia: todos los derechos reservados. Proyecto personal.
