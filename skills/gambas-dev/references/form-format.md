# Gambas `.form` format

A `.form` file is plain text. It describes the control tree; event handlers and logic live in the **companion `.class` file of the same base name**.

## Grammar

Verified example from the official source tree (`.src/FMain.form`):

```
# Gambas Form File 3.0

{ Form Form
  MoveScaled(0,0,32,61)
  Background = &H525252&
  Icon = Picture["Phone,.png"]
  Resizable = False
  Utility = True
  { tbNumber TextBox
    MoveScaled(3,5,26,6)
    Font = Font["Bold,+4"]
    Background = &HBBBFB7&
    Alignment = Align.Right
    ReadOnly = True
  }
  { btnDial Button
    MoveScaled(3,15,12,6)
    ToolTip = ("Dial")
    Picture = Picture["green.png"]
  }
}
```

Rules:

- Header comment: `# Gambas Form File 3.0`.
- Each control is a brace block: `{ <Name> <ClassName>` on one line, properties inside, `}` to close.
- The root is `{ Form Form }` (or another top-level container class).
- Property assignment: `Property = Value`.
- Nesting defines parent/child: a block inside another block is a child control.
- Geometry uses `MoveScaled(x, y, w, h)` in **scaled units**, not raw pixels. In `.class` code the aliases `.X`, `.Y`, `.Width`, `.Height` refer to real geometry. Prefer `MoveScaled` in `.form` so the layout adapts to DPI.
- Values: booleans `True`/`False`, colors `&HRRGGBB&`, strings plain or `("translatable text")`, enums like `Align.Right`, resources like `Picture["name.png"]` and `Font["Bold,+4"]`.

## Adding a control

Insert a new brace block as a child of the intended parent. Assign a unique control name and a valid class name, then position it:

```
  { btnOK Button
    MoveScaled(4,24,10,6)
    Text = ("OK")
  }
```

Then add the matching event handler in the companion `.class` file:

```
Public Sub btnOK_Click()
  Me.Close
End
```

Event handlers follow `<ControlName>_<Event>` (e.g. `btnOK_Click`, `Form_Open`, `tbNumber_Change`). Group events by giving several controls the same event name via an action group in code.

## Things to watch

- Control names are case-sensitive and must be valid identifiers; they become members of the form class.
- Controls are **private by default**. Set `ControlPublic=1` in `.project` if other classes must access them.
- A `.form` without its companion `.class` will not have behavior; a `.class` referencing a control not present in the `.form` fails to compile.
- To verify the generated code for a form, run `gbc3 -F .src/FMain.form`. This prints the code Gambas derives from the form and is an excellent way to catch layout/semantic mistakes without the IDE.
- Keep brace balance exact. Use `scripts/form_probe.py` to validate structure and list controls before compiling.
