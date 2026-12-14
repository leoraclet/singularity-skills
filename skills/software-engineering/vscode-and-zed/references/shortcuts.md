# VS Code and Zed: shortcuts that matter

Windows/Linux defaults. macOS: Ctrl becomes Cmd and Alt becomes Option in almost every binding
(terminal toggle stays Ctrl+`). Find or rebind anything: VS Code `Ctrl+K Ctrl+S`; Zed
`zed: open keymap` (Zed defaults were checked against its `default-windows.json` and
`default-linux.json` keymaps; Linux differs where noted). Zed `base_keymap` can switch the
whole layout to VSCode, JetBrains, SublimeText, Emacs and others.

## Contents
- Navigation
- Multi-cursor and selection
- Refactor and code intelligence
- Run, debug, panels
- AI
- Customizing keybindings
- Zed vim and helix mode

## Navigation

| Action | VS Code | Zed |
|---|---|---|
| Command palette | Ctrl+Shift+P / F1 | Ctrl+Shift+P / F1 |
| Open file by name | Ctrl+P | Ctrl+P |
| Symbol in file | Ctrl+Shift+O (or `@` in Ctrl+P) | Ctrl+Shift+O |
| Symbol in project | Ctrl+T (or `#` in Ctrl+P) | Ctrl+T |
| Go to line | Ctrl+G (or `:` in Ctrl+P) | Ctrl+G |
| Search in files | Ctrl+Shift+F, replace Ctrl+Shift+H | Ctrl+Shift+F (multibuffer results, edit in place) |
| Back / forward | Alt+Left / Alt+Right | Alt+Left / Alt+Right |
| Recent projects | Ctrl+R | Ctrl+R (Windows) |
| Next problem | F8 | F8 |
| Next git change | Alt+F5 | Alt+. |

## Multi-cursor and selection

| Action | VS Code | Zed |
|---|---|---|
| Add next occurrence | Ctrl+D (skip: Ctrl+K Ctrl+D) | Ctrl+D |
| All occurrences | Ctrl+Shift+L | Alt+Enter in buffer search |
| Cursor above / below | Ctrl+Alt+Up/Down | Ctrl+Alt+Up/Down (Windows), Shift+Alt+Up/Down (Linux) |
| Cursor at each selected line end | Shift+Alt+I | no default binding; search the palette for "split selection" |
| Column (box) select | Shift+Alt+drag | mouse modifier differs per OS (check current) |
| Undo last cursor/selection | Ctrl+U | Ctrl+U |
| Expand / shrink selection by syntax | Shift+Alt+Right / Left | Shift+Alt+Right / Left |

Expert pattern: Ctrl+D through matches, then edit all at once; for structured edits across files,
Zed's project search results are an editable multibuffer: change them in place and save all.

## Refactor and code intelligence

| Action | VS Code | Zed |
|---|---|---|
| Rename symbol | F2 | F2 |
| Quick fix / code actions | Ctrl+. | Ctrl+. |
| Refactor menu (extract function/variable) | Ctrl+Shift+R | via Ctrl+. |
| Go to definition / peek | F12 / Alt+F12 | F12 |
| Find all references | Shift+F12 (peek), Shift+Alt+F12 (panel) | Shift+Alt+F12 |
| Go to implementation | Ctrl+F12 | Ctrl+F12 (Windows), Shift+F12 (Linux) |
| Format document | Shift+Alt+F (Windows), Ctrl+Shift+I (Linux) | Shift+Alt+F (Windows) |
| Toggle comment | Ctrl+/ | Ctrl+/ |
| Move line up/down | Alt+Up/Down | Alt+Up/Down |

## Run, debug, panels

| Action | VS Code | Zed |
|---|---|---|
| Run build task | Ctrl+Shift+B | Shift+Alt+T (spawn task), Ctrl+Shift+R (rerun) |
| Start debugging | F5 | F4 |
| Toggle breakpoint | F9 | F9 |
| Step over / into | F10 / F11 | F10 / F11 (Windows), F7 / F11 (Linux) |
| Terminal | Ctrl+` | Ctrl+` |
| Source control / git panel | Ctrl+Shift+G | Ctrl+Shift+G |
| Explorer / project panel | Ctrl+Shift+E | Ctrl+Shift+E |
| Problems / diagnostics | Ctrl+Shift+M | Ctrl+Shift+M |
| Settings | Ctrl+, | Ctrl+, (file: Ctrl+Alt+,) |

## AI

| Action | VS Code | Zed |
|---|---|---|
| Chat / agent panel | Ctrl+Alt+I | Ctrl+Shift+/ (Windows), Ctrl+? (Linux) |
| Inline chat / inline assist | Ctrl+I | Ctrl+Enter in editor |
| Accept edit prediction | Tab | Tab, or Alt+L when it conflicts with completions |

## Customizing keybindings

VS Code `keybindings.json`, scoped with a `when` clause; a leading `-` removes a default:

```json
[
  { "key": "ctrl+alt+f", "command": "workbench.action.tasks.runTask", "args": "flash" },
  { "key": "ctrl+shift+r", "command": "-editor.action.refactor" }
]
```

Zed `keymap.json`, scoped by `context`; `null` unbinds:

```json
[
  { "context": "Workspace", "bindings": { "ctrl-alt-f": ["task::Spawn", { "task_name": "flash" }] } },
  { "context": "Editor", "bindings": { "ctrl-shift-r": null } }
]
```

Check conflicts: VS Code "Show Same Keybindings" in the keybindings editor; Zed `dev: open key
context view` shows the active context and which binding fired.

## Zed vim and helix mode

- `"vim_mode": true` (or `"helix_mode": true`) in settings; toggle with `workspace: toggle vim
  mode` from the palette.
- Zed adds LSP-aware motions and multi-cursor to vim; the full list is on the Vim Mode docs page.
- Insert-mode escape chords (`jk`) are keymap entries in context `vim_mode == insert`.
- VS Code equivalent: the VSCodeVim or VSCode Neovim extension (the latter embeds real Neovim).
