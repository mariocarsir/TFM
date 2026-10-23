# CapturasPortapapeles

- **Fecha de la petición:** 17/10/2026 14:09
- **Contexto (cuándo):** en la sesión «Comparación BBDD», después de que Claude diagnosticara por qué no le llegaban las capturas de pantalla. Durante tres mensajes (16 y 17/10) Mario adjuntó varias capturas con Ctrl+Alt+V y no llegó ninguna. Claude comprobó que el script funciona en una prueba aislada, pero que su diseño solo recoge una imagen por mensaje y la pierde si después se copia texto.
- **Objetivo (por qué):** arreglar la herramienta de capturas en otra sesión, sin ensuciar el worktree de la comparación de bases de datos de radiación, para poder adjuntar varias capturas en un mismo mensaje aunque se peguen rutas o texto después.

---

## Prompt

```markdown
# Arreglar la herramienta de capturas: varias imágenes por mensaje desde el historial del portapapeles (17/10/2026)

Contexto: Mario adjunta capturas de pantalla escribiendo «[captura]» en el prompt de Claude Code,
dentro del terminal de VS Code (Windows 10, Windows PowerShell 5.1). La herramienta tiene tres piezas:

1. **Atajo de VS Code** — `C:\Users\Usuario\AppData\Roaming\Code\User\keybindings.json`:
   `ctrl+alt+v` → `workbench.action.terminal.sendSequence` con el texto `"[captura] "`
   (`when: terminalFocus`). Solo escribe ese texto; NO pega ninguna imagen.
2. **Hook `UserPromptSubmit`** — `C:\Users\Usuario\.claude\settings.json`: si el prompt contiene
   `[captura]`, pasa la entrada a
   `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$HOME/.claude/scripts/pegar-captura.ps1"`
   (timeout 20 s).
3. **Script** — `C:\Users\Usuario\.claude\scripts\pegar-captura.ps1`: al enviar el mensaje, mira el
   portapapeles con `System.Windows.Forms.Clipboard`. Si hay imagen, la guarda en
   `TFM\Prompts\Capturas\AAAA-MM-DD_HHMM.png` y devuelve un `additionalContext` con la ruta para
   que Claude la abra con Read. Si no la hay, avisa de que no se adjuntó.

## Diagnóstico ya hecho (17/10/2026, no repetir)

- El script funciona: en una prueba aislada (imagen de prueba en el portapapeles + entrada con
  `[captura]`) guardó el PNG y devolvió el JSON correcto. El proceso ve el portapapeles del usuario
  (sesión interactiva 1, hilo STA).
- **Fallo de diseño 1:** el portapapeles solo guarda lo último copiado. Si Mario copia una ruta o
  un texto después de las capturas (lo hizo en los tres mensajes), la imagen se pierde.
- **Fallo de diseño 2:** solo se guarda UNA imagen por mensaje, aunque el prompt tenga varios
  `[captura]`.
- Los mensajes llegaron con `pastedContents` vacío en `~/.claude/history.jsonl`: no hubo ninguna
  imagen nativa adjunta.
- El **historial del portapapeles de Windows está activado**
  (`HKCU:\Software\Microsoft\Clipboard\EnableClipboardHistory = 1`).
- Las últimas capturas guardadas con éxito son del 12/10/2026 (`Prompts\Capturas\2026-10-12_2311.png`).

## Qué hay que hacer

1. **No hace falta worktree para el script**: está en `~/.claude/scripts/`, fuera del repositorio.
   Antes de tocarlo, haz una copia `pegar-captura.ps1.bak` en la misma carpeta.
2. Reescribe el script para que:
   - cuente cuántos `[captura]` hay en el prompt (N);
   - lea el **historial del portapapeles de Windows** con la API WinRT
     `Windows.ApplicationModel.DataTransfer.Clipboard.GetHistoryItemsAsync()` desde Windows
     PowerShell 5.1 (cargar el tipo WinRT y esperar la operación asíncrona; investiga el patrón
     correcto para 5.1 antes de escribir);
   - tome las **N imágenes más recientes** del historial, ignorando los elementos de texto, y las
     guarde en orden cronológico (la primera captura = `[captura]` 1) como
     `AAAA-MM-DD_HHMM.png`, `_2`, `_3`…;
   - si el historial no está disponible o falla, vuelva al comportamiento actual (portapapeles
     actual);
   - si encuentra menos imágenes que N, guarde las que haya y avise de cuántas faltan;
   - devuelva en `additionalContext` la lista de rutas en el orden de los `[captura]`, para que
     Claude sepa qué captura corresponde a cada punto del mensaje;
   - termine dentro del timeout de 20 s (súbelo en `settings.json` solo si hace falta y explica por qué).
3. **Riesgo a controlar:** que se cuelen imágenes antiguas del historial que no son de este
   mensaje. Propón un criterio (por ejemplo, ignorar las anteriores al último mensaje enviado o a
   un margen de X minutos) y explícaselo a Mario antes de fijarlo.
4. **Prueba sin romperle el portapapeles a Mario:** guarda su contenido actual, mete dos o tres
   imágenes de prueba distintas (colores diferentes), copia un texto después y ejecuta el script con
   una entrada de prueba con varios `[captura]`. Comprueba que salen todas, en orden. Borra los PNG
   de prueba y restaura el portapapeles.
5. Valora en una línea si el pegado nativo de imágenes de Claude Code (`alt+v` →
   `chat:imagePaste` en `~/.claude/keybindings.json`) haría innecesario el hook. Pídele a Mario
   que lo pruebe una vez en el terminal de VS Code, porque no se puede probar sin la interfaz.
6. Al terminar, dile a Mario cómo usarlo: hacer las capturas (Win+Shift+S), escribir el mensaje
   con un `[captura]` por imagen en el sitio que toque y enviar, aunque haya copiado texto entre medias.

Restricciones: no toques `TFM_DataCenter` ni nada del repositorio del TFM. Explica los cambios en
español y en términos sencillos (Mario no es programador). Si algo no se puede hacer en
PowerShell 5.1, dilo y propón la alternativa antes de implementarla.
```
