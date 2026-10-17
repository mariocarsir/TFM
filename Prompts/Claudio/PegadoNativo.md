# PegadoNativo

- **Fecha de la petición:** 17/10/2026 14:27
- **Contexto (cuándo):** en la sesión de integración de `CapturasPortapapeles`, después de que Claude reescribiera `pegar-captura.ps1` para leer el historial del portapapeles (varias capturas por mensaje, probado con éxito). Mario recordó que el atajo Ctrl+Alt+V + `[captura]` se creó solo porque el pegado nativo de Claude Code (Alt+V → `[Image #1]`…`[Image #5]`) dejó de funcionar, y Claude le dio una lista de causas probables sin ejecutar nada.
- **Objetivo (por qué):** diagnosticar y arreglar juntos el pegado nativo de imágenes en otra sesión. Si vuelve a funcionar, la solución de Ctrl+Alt+V pierde casi todo su valor y se puede retirar.

---

## Prompt

```markdown
# Arreglar el pegado nativo de imágenes de Claude Code (Alt+V) en Windows (17/10/2026)

Contexto: Mario trabaja con Claude Code en el terminal integrado de VS Code (Windows 10 Pro,
Windows PowerShell 5.1, teclado en español). Antes podía pegar tantas imágenes como quisiera con
**Alt+V**, tanto en master como en worktrees, y Claude Code las adjuntaba como `[Image #1]`,
`[Image #2]`… en el prompt. En algún momento dejó de funcionar y, como apaño, se montó otra vía:

- **Atajo de VS Code** (`C:\Users\Usuario\AppData\Roaming\Code\User\keybindings.json`):
  `ctrl+alt+v` → `workbench.action.terminal.sendSequence` con `"[captura] "` (`when: terminalFocus`).
- **Hook `UserPromptSubmit`** (`C:\Users\Usuario\.claude\settings.json`) que llama a
  `C:\Users\Usuario\.claude\scripts\pegar-captura.ps1`, reescrito el 17/10/2026 para leer el
  historial del portapapeles de Windows (varias capturas por mensaje). Copia previa en
  `pegar-captura.ps1.bak`.

Si el pegado nativo vuelve a funcionar, Mario prefiere quedarse con él (ve la imagen adjunta antes
de enviar y no depende de scripts), y el apaño se podría retirar.

## Lo que ya se sabe (no repetir)

- `C:\Users\Usuario\.claude\keybindings.json` tiene `"alt+v": "chat:imagePaste"` en el contexto
  `Chat`. No se vio ningún otro atajo de Claude Code que choque con él, pero no se ha descartado
  del todo.
- El historial del portapapeles de Windows está activado y el portapapeles es legible desde
  PowerShell 5.1: tanto `System.Windows.Forms.Clipboard` como la API WinRT
  `Windows.ApplicationModel.DataTransfer.Clipboard` funcionan desde un proceso lanzado por Claude.
- En `~/.claude/history.jsonl` los mensajes en los que Mario intentó adjuntar capturas llegaron
  con `pastedContents` vacío: Claude Code no recibió ninguna imagen nativa.

## Hipótesis a comprobar (de más a menos probable)

1. **VS Code intercepta Alt+V** antes de que llegue al terminal: un atajo propio o de una
   extensión en `keybindings.json` de VS Code, el mnemónico del menú «Ver» (revisar
   `terminal.integrated.allowMnemonics`, `terminal.integrated.commandsToSkipShell`,
   `terminal.integrated.sendKeybindingsToShell`, `window.titleBarStyle`/`customMenuBarAltFocus`),
   o cómo envía VS Code la tecla Alt al terminal.
2. **Claude Code no consigue leer la imagen del portapapeles** en Windows: averigua cómo la lee
   (qué comando o API usa), reprodúcelo a mano y mira si falla (permisos, ruta de OneDrive con
   tilde, temporales, formato de la imagen de Win+Shift+S).
3. **Regresión de una versión de Claude Code**: anota la versión instalada (`claude --version`) y
   busca en la documentación oficial y en los issues públicos de `anthropics/claude-code` si hay
   un fallo conocido de pegado de imágenes en Windows o en el terminal de VS Code, y si hay
   solución o versión corregida.
4. **Choque en `~/.claude/keybindings.json`**: confirma que nada más usa `alt+v` y si existe un
   atajo alternativo para `chat:imagePaste` que se pueda probar (por ejemplo, otro sin Alt).

## Cómo trabajar

1. Empieza por todo lo que puedas comprobar tú sin la interfaz: configuración de VS Code,
   versión de Claude Code, documentación e issues, lectura del portapapeles a mano. No cambies
   nada todavía.
2. Pregúntale a Mario lo que solo él sabe, en un único mensaje:
   - cuándo dejó de funcionar, más o menos, y si coincidió con alguna actualización (Claude Code,
     VS Code, Windows) o con algún cambio de configuración;
   - qué pasa exactamente al pulsar Alt+V: nada, se abre un menú, se escribe una «v», sale un
     mensaje de error…
3. Pídele **una prueba corta** que separe la hipótesis 1 de las demás: hacer una captura con
   Win+Shift+S y pulsar Alt+V (a) en el terminal de VS Code y (b) en una ventana normal de
   PowerShell o de Windows Terminal con `claude` abierto. Dile exactamente qué tiene que mirar.
4. Con el resultado, propón el arreglo concreto **y explícaselo antes de aplicarlo**. Antes de
   tocar cualquier fichero de configuración (VS Code o Claude Code), haz una copia `.bak` en la
   misma carpeta.
5. Tras el arreglo, pídele que pruebe a pegar varias imágenes seguidas (deben salir como
   `[Image #1]`, `[Image #2]`…), en master y en un worktree.
6. Si funciona, pregúntale si quiere retirar el apaño (atajo Ctrl+Alt+V en VS Code y hook
   `UserPromptSubmit`) o dejarlo como reserva. No lo retires sin su visto bueno.
7. Si no se puede arreglar (por ejemplo, un fallo de Claude Code sin solución todavía), dilo
   claro, enlaza el issue si existe y deja el apaño de `[captura]` como solución vigente.

Restricciones: no toques nada del repositorio del TFM (todo esto está en la configuración de
VS Code y de `~/.claude/`). Mario no es programador: explica cada paso en español y con palabras
sencillas, y dile en cada prueba qué tiene que pulsar y qué tiene que mirar.
```
