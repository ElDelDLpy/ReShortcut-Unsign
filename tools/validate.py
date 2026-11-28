#!/usr/bin/env python3
"""Revisa la estructura del atajo: bloques, referencias, UUID y script incrustado.

Uso: python3 tools/validate.py
"""
import base64, json, plistlib, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def refs(o):
    if isinstance(o, dict):
        if o.get("Type") == "ActionOutput":
            yield o["OutputUUID"]
        for v in o.values():
            yield from refs(v)
    elif isinstance(o, list):
        for v in o:
            yield from refs(v)

def var_refs(o):
    if isinstance(o, dict):
        if o.get("Type") == "Variable" and "VariableName" in o:
            yield o["VariableName"]
        for v in o.values():
            yield from var_refs(v)
    elif isinstance(o, list):
        for v in o:
            yield from var_refs(v)

def main():
    wf = plistlib.loads((ROOT / "src" / "ReShortcut-Unsign.plist").read_bytes())
    errors, seen, stack, script = [], set(), [], None
    setvars = {"Repeat Item"}          # variables ya definidas (Repeat Item la crea el bucle)
    menus, cond_input, check_menu_seen = {}, {}, False
    for i, action in enumerate(wf["WFWorkflowActions"]):
        p = action["WFWorkflowActionParameters"]
        ident = action["WFWorkflowActionIdentifier"].rsplit(".", 1)[-1]
        errors += [f"acción {i}: referencia a una salida inexistente {r}" for r in refs(p) if r not in seen]
        errors += [f"acción {i}: usa la variable «{v}» antes de definirla" for v in sorted(set(var_refs(p))) if v not in setvars]
        if ident == "setvariable":
            setvars.add(p["WFVariableName"])
        uid = p.get("UUID")
        if uid:
            if uid in seen:
                errors.append(f"acción {i}: UUID repetido")
            seen.add(uid)
        mode, group = p.get("WFControlFlowMode"), p.get("GroupingIdentifier")
        if mode == 0:
            stack.append(group)
            if ident == "conditional":
                cond_input[group] = p.get("WFInput", {}).get("Variable", {}).get("Value", {}).get("VariableName")
        elif mode is not None:
            if not stack or stack[-1] != group:
                errors.append(f"acción {i}: bloque mal anidado")
            elif mode == 2:
                stack.pop()
        if ident == "choosefrommenu":
            if mode == 0:
                menus[group] = [len(p["WFMenuItems"]), 0]
                prompt = p.get("WFMenuPrompt")
                atts = prompt["Value"]["attachmentsByRange"].values() if isinstance(prompt, dict) else []
                names = {a.get("OutputName") for a in atts}
                check_menu_seen = check_menu_seen or "menu_check_title" in names
            elif mode == 1 and group in menus:
                menus[group][1] += 1
        if p.get("CustomOutputName") == "URL de versión":
            # el aviso previo (Revisar ahora / Omitir) va antes de consultar version.json
            if not check_menu_seen:
                errors.append("falta el aviso previo (menu_check_title) antes de consultar version.json")
            if "Buscar" not in [cond_input.get(g) for g in stack]:
                errors.append("la consulta de version.json debe ir dentro de «Si Buscar es si» (así Omitir no busca)")
        if p.get("CustomOutputName") == "Script base64":
            script = base64.b64decode(p["WFTextActionText"])
    def tokens(o):
        if isinstance(o, dict):
            if "string" in o and "attachmentsByRange" in o:
                yield o
            for v in o.values():
                yield from tokens(v)
        elif isinstance(o, list):
            for v in o:
                yield from tokens(v)
    for i, action in enumerate(wf["WFWorkflowActions"]):
        for t in tokens(action["WFWorkflowActionParameters"]):
            pos = [len(t["string"][:n].encode("utf-16-le")) // 2 for n, ch in enumerate(t["string"]) if ch == "\ufffc"]
            got = sorted(int(k.strip("{}").split(",")[0]) for k in t["attachmentsByRange"])
            if pos != got:
                errors.append(f"acción {i}: las variables de un texto no coinciden con sus posiciones")
    if stack:
        errors.append("hay bloques sin cerrar")
    errors += [f"menú {g[:8]}: {n} opciones y {c} casos" for g, (n, c) in menus.items() if n != c]
    menus_all = [a["WFWorkflowActionParameters"] for a in wf["WFWorkflowActions"]
                 if a["WFWorkflowActionIdentifier"].endswith("choosefrommenu")
                 and a["WFWorkflowActionParameters"].get("WFControlFlowMode") == 0]
    def menu_text(p):
        pr = p.get("WFMenuPrompt")
        return pr["Value"]["string"] if isinstance(pr, dict) else (pr or "")
    def menu_items(p):
        return [it["WFValue"]["Value"]["string"] if isinstance(it, dict) else it for it in p.get("WFMenuItems", [])]
    def item_names(p):
        out = []
        for it in p.get("WFMenuItems", []):
            if isinstance(it, dict):
                out += [a.get("OutputName") for a in it["WFValue"]["Value"]["attachmentsByRange"].values()]
        return out
    main_menu = [p for p in menus_all if menu_text(p).startswith("\U0001f513 RSU v")]
    if len(main_menu) != 1:
        errors.append("no encontré el menú principal (el que empieza con «🔓 RSU v»)")
    else:
        prompt = main_menu[0]["WFMenuPrompt"]["Value"]
        if "Version" not in [a.get("VariableName") for a in prompt["attachmentsByRange"].values()]:
            errors.append("el menú principal debe decir «RSU v» y la variable Version")
        if "cfg_language" in item_names(main_menu[0]):
            errors.append("Idioma / Language debe estar dentro de Configuración, no en el menú principal")
    cfg_menus = [p for p in menus_all if "cfg_language" in item_names(p) and p not in main_menu]
    if len(cfg_menus) != 1 or "\U0001f33f" not in menu_text(cfg_menus[0]) + "".join(menu_items(cfg_menus[0])):
        errors.append("Configuración debe tener Idioma / Language y Rama")
    all_text = json.dumps(plistlib.loads((ROOT / "src" / "ReShortcut-Unsign.plist").read_bytes()), ensure_ascii=False, default=str)
    for a in wf["WFWorkflowActions"]:
        u = a["WFWorkflowActionParameters"].get("WFURLActionURL")
        s = u["Value"]["string"] if isinstance(u, dict) else (u or "")
        if "raw.githubusercontent.com/ElDelDLpy/ReShortcut-Unsign/" in s and "\ufffc/shortcut/" not in s:
            errors.append("las URL de GitHub del atajo deben ir bajo <rama>/shortcut/")
    for bad in ("\U0001f41a", "cfg_ashell", "alert_native_title", "alert_ashell_title", "\"Canal\""):
        if bad in all_text:
            errors.append(f"sobra {bad!r} en el atajo (0.1.3 lo quita)")
    def render(tk):
        v = tk["Value"]; s = v["string"]
        for r, att in v["attachmentsByRange"].items():
            s = s.replace("\ufffc", "X", 1)
        return s
    cfg_acts = [a for a in wf["WFWorkflowActions"] if a["WFWorkflowActionParameters"].get("CustomOutputName", "").startswith("Config ")
                and isinstance(a["WFWorkflowActionParameters"].get("WFTextActionText"), dict)
                and a["WFWorkflowActionParameters"]["WFTextActionText"]["Value"]["string"].startswith("{")]
    clave = {"version", "idioma", "frecuencia", "aviso", "rama", "ashell", "revision"}
    for a in cfg_acts:
        try:
            if set(json.loads(render(a["WFWorkflowActionParameters"]["WFTextActionText"]))) != clave:
                errors.append("una plantilla de config.txt no tiene las 7 claves")
        except ValueError:
            errors.append("una plantilla de config.txt no es JSON válido")
    ini = [a for a in cfg_acts if a["WFWorkflowActionParameters"]["CustomOutputName"] == "Config inicial"]
    if len(ini) != 1:
        errors.append("falta la plantilla «Config inicial» (valores por defecto)")
    else:
        t = ini[0]["WFWorkflowActionParameters"]["WFTextActionText"]["Value"]["string"]
        for k, v in (("frecuencia", "semanal"), ("aviso", "si"), ("rama", "main"), ("idioma", "pendiente")):
            if '"%s":"%s"' % (k, v) not in t:
                errors.append("«Config inicial»: %s debe ser %s (el aviso previo va activado por defecto)" % (k, v))
    saves = [a["WFWorkflowActionParameters"].get("WFFileDestinationPath") for a in wf["WFWorkflowActions"]
             if a["WFWorkflowActionIdentifier"].endswith("documentpicker.save")]
    if "ReShortcutUnsign/config.txt" not in saves:
        errors.append("falta guardar ReShortcutUnsign/config.txt (configuración y cambio de versión)")
    otros = {x for x in saves if isinstance(x, str) and x.startswith("ReShortcutUnsign/") and not x.endswith("config.txt") and "/lang/" not in x}
    if otros:
        errors.append("quedan archivos sueltos de configuración: %s" % sorted(otros))
    if script != (ROOT / "src" / "unsign.py").read_bytes():
        errors.append("el script incrustado no coincide con src/unsign.py (ejecuta build.py)")
    es = json.loads((ROOT / "shortcut" / "lang" / "es.json").read_text(encoding="utf-8"))
    embedded = [a["WFWorkflowActionParameters"]["WFTextActionText"] for a in wf["WFWorkflowActions"]
                if a["WFWorkflowActionParameters"].get("CustomOutputName") == "Idioma base"]
    if [json.loads(t) for t in embedded] != [es]:
        errors.append("el español incrustado no coincide con shortcut/lang/es.json (ejecuta build.py)")
    for path in sorted((ROOT / "shortcut" / "lang").glob("*.json")):
        pack = json.loads(path.read_text(encoding="utf-8"))
        if set(pack) != set(es):
            errors.append(f"{path.name}: claves distintas a es.json")
        errors += [f"{path.name}: la clave {k} lleva punto" for k in pack if "." in k]
    ver = json.loads((ROOT / "shortcut" / "version.json").read_text(encoding="utf-8"))["version"]
    readme = re.search(r"\*\*Versión:\*\* (\S+)", (ROOT / "Readme.md").read_text(encoding="utf-8"))
    change = re.search(r"^## (\S+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    shortcut = [a["WFWorkflowActionParameters"]["WFTextActionText"] for a in wf["WFWorkflowActions"]
                if a["WFWorkflowActionParameters"].get("CustomOutputName") == "Versión valor"]
    for name, v in (("Readme.md", readme and readme.group(1)),
                    ("CHANGELOG.md", change and change.group(1)),
                    ("atajo", shortcut[0] if len(shortcut) == 1 else None)):
        if v != ver:
            errors.append(f"versión de {name} ({v}) distinta a version.json ({ver})")
    url = json.loads((ROOT / "shortcut" / "version.json").read_text(encoding="utf-8")).get("url", "")
    pattern = [a["WFWorkflowActionParameters"]["WFMatchTextPattern"] for a in wf["WFWorkflowActions"]
               if a["WFWorkflowActionParameters"].get("CustomOutputName") == "Enlace válido"]
    if url and (len(pattern) != 1 or not re.search(pattern[0], url, re.I)):
        errors.append("version.json: url no es un enlace que el atajo acepte")
    comment = next((a["WFWorkflowActionParameters"].get("WFCommentActionText", "") for a in wf["WFWorkflowActions"]
                    if a["WFWorkflowActionIdentifier"].endswith(".comment")), "")
    cv = re.search(r"\bv(\d+\.\d+\.\d+)", comment)
    if not cv or cv.group(1) != ver:
        errors.append(f"versión del comentario inicial ({cv and cv.group(1)}) distinta a version.json ({ver})")
    acts = wf["WFWorkflowActions"]
    names = [x["WFWorkflowActionParameters"].get("CustomOutputName") for x in acts]
    try:
        i = names.index("Misma versión")
        m = acts[i]["WFWorkflowActionParameters"]
        c = acts[i + 1]["WFWorkflowActionParameters"]
        used_in = [v.get("OutputName") for v in m["text"]["Value"]["attachmentsByRange"].values()]
        ok = (acts[i]["WFWorkflowActionIdentifier"].endswith("text.match")
              and used_in == ["Versión remota texto", "Versión valor"]
              and "Versión remota texto" in names[:i]
              and c.get("WFCondition") == 101
              and c["WFInput"]["Variable"]["Value"]["OutputUUID"] == m["UUID"])
    except (ValueError, KeyError, IndexError):
        ok = False
    if not ok:
        errors.append("la comparación de versión debe ser: Texto(remota) | Versión valor -> coincidencia -> Si «no tiene ningún valor»")
    used = {a["WFWorkflowActionParameters"]["WFDictionaryKey"] for a in wf["WFWorkflowActions"]
            if a["WFWorkflowActionIdentifier"].endswith(".getvalueforkey")
            and a["WFWorkflowActionParameters"].get("WFInput", {}).get("Value", {}).get("VariableName") == "Textos"
            and isinstance(a["WFWorkflowActionParameters"].get("WFDictionaryKey"), str)}
    errors += [f"el atajo usa la clave {k} y no está en es.json" for k in sorted(used - set(es))]
    # 0.1.7: el atajo nuevo se abre en Atajos, no en «App predeterminada»
    openin = [a["WFWorkflowActionParameters"] for a in wf["WFWorkflowActions"] if a["WFWorkflowActionIdentifier"].endswith(".openin")]
    if len(openin) != 1 or openin[0].get("WFAppIdentifier") != "com.apple.shortcuts":
        errors.append("«Abrir» el atajo descargado debe abrirse en Atajos (com.apple.shortcuts), no en la app predeterminada")
    # 0.1.7: el menú de actualización dice de qué rama viene
    upd = [p for p in menus_all if "menu_update_title" in json.dumps(p.get("WFMenuPrompt"))]
    if len(upd) != 1 or "menu_update_branch" not in json.dumps(upd[0].get("WFMenuPrompt")) or "Rama etiqueta" not in json.dumps(upd[0].get("WFMenuPrompt")):
        errors.append("el menú de actualización debe decir la rama (menu_update_branch + Rama etiqueta)")
    # 0.1.7: ningún texto visible queda fijo en un idioma, salvo los del selector de idioma (aún no hay idioma elegido)
    fijos = {"Idioma / Language", "Idioma guardado", "Español", "Internet required", "Language saved", "English",
             "English is downloaded the first time you use it, so you need an internet connection. If the download fails, you will be asked again.",
             "Error", "No pude descargar el idioma. / Could not download the language."}
    def literal(v):
        s = v["Value"]["string"] if isinstance(v, dict) and "Value" in v else v
        return re.sub(r"[^\W\d_]*RSU v", "", s.replace("\ufffc", "")) if isinstance(s, str) else ""
    for i, a in enumerate(wf["WFWorkflowActions"]):
        p = a["WFWorkflowActionParameters"]
        textos = [p.get(k) for k in ("WFMenuPrompt", "WFAlertActionTitle", "WFAlertActionMessage", "WFAskActionPrompt")]
        if p.get("WFControlFlowMode") == 0:
            textos += [it["WFValue"] if isinstance(it, dict) else it for it in p.get("WFMenuItems", [])]
        for t in textos:
            if t is None:
                continue
            letras = " ".join(re.findall(r"[A-Za-zÀ-ÿ]{2,}", literal(t)))
            if letras and letras not in {" ".join(re.findall(r"[A-Za-zÀ-ÿ]{2,}", f)) for f in fijos} and letras != "RSU":
                errors.append(f"acción {i}: texto fijo «{letras[:40]}»; debe ser una clave de shortcut/lang")
    # 0.1.8: la cantidad de acciones se avisa en cuanto se sabe, antes de pedir el nombre y guardar
    names_seq = [a["WFWorkflowActionParameters"].get("CustomOutputName") for a in wf["WFWorkflowActions"]]
    alerts_done = [i for i, a in enumerate(wf["WFWorkflowActions"]) if a["WFWorkflowActionIdentifier"].endswith(".alert")
                   and "alert_done_" in json.dumps(a["WFWorkflowActionParameters"].get("WFAlertActionMessage"))]
    if len(alerts_done) != 2 or "Nombre archivo" not in names_seq or max(alerts_done) > names_seq.index("Nombre archivo"):
        errors.append("los avisos alert_done_* deben salir antes de pedir el nombre del archivo (Nombre archivo)")
    if errors:
        raise SystemExit("\n".join(errors))
    print("OK")

if __name__ == "__main__":
    main()
