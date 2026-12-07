# Gambas language — offline cheat sheet

Gambas is BASIC-like but is **not** VB6/VBA source-compatible. Do not assume VB idioms compile unchanged. For exhaustive keyword semantics see `references/official-docs.md` (official wiki links, including Chinese `?l=zh` pages).

## File types

| Extension | Role |
| --- | --- |
| `.class` | a class; also holds code for a same-named `.form` |
| `.form` | control tree and properties for a form |
| `.module` | a module (static/global functions) |
| `.project` | project metadata at the directory root |

Each source file starts with a comment marker, e.g. `' Gambas class file`.

## Datatypes

| Type | Range / meaning | Default | Size |
| --- | --- | --- | --- |
| `Boolean` | True / False | False | 1 byte |
| `Byte` | 0…255 | 0 | 1 byte |
| `Short` | −32768…32767 | 0 | 2 bytes |
| `Integer` | 32-bit signed | 0 | 4 bytes |
| `Long` | 64-bit signed | 0 | 8 bytes |
| `Single` | float, C `float` | 0.0 | 4 bytes |
| `Float` | float, C `double` | 0.0 | 8 bytes |
| `Date` | date + time | Null | 8 bytes |
| `String` | variable-length UTF-8 | Null | 4/8 bytes |
| `Variant` | any type | Null | 12/16 bytes |
| `Object` | anonymous object reference | Null | 4/8 bytes |
| `Pointer` | memory address | 0 | 4/8 bytes |
| `Complex` | complex number | — | — |

Arrays use `[]`, not `()` as in VB: `Dim a As New Integer[10]`, `Dim m As New Float[3, 3]`, `Dim s As String[]` (dynamic array). Indices are **0-based**. Max 8 dimensions.

## Declarations

```gambas
Dim x As Integer                  ' local variable
Private mCount As Integer         ' field, class-scoped
Public Name As String             ' public field
Const MAX As Integer = 100
Dim aButtons[13] As Button        ' embedded array (fixed, declared inline)
Dim a As New String[10]           ' allocated array
```

- Gambas behaves as if `Option Explicit` is always on — declare before use.
- There are **no project-wide globals**. Use a `Global` class with public static fields.
- Simple types are passed **by value**; objects, arrays and collections by reference. Use `ByRef` to pass a simple type by reference.

## Control flow

```gambas
If cond Then
  ...
Else If other Then
  ...
Else
  ...
Endif                              ' ONE word: Endif

Select Case value
  Case 1, 2
    ...
  Case Else
    ...
End Select

For i = 1 To 10                    ' inclusive; use DOWNTO to count down
  ...
Next

For Each item In collection
  ...
Next

While cond
  ...
Wend

Repeat
  ...
Until cond

Do
  ...
Loop
```

`With obj ... End With` groups property assignments. `Continue` / `Break` work in loops.

## Procedures and functions

```gambas
Public Sub Form_Open()
  ...
End

Private Function Add(a As Integer, b As Integer) As Integer
  Return a + b
End
```

- `End` closes any Sub/Function block (not `End Sub` / `End Function`).
- Return a value with `Return <expr>` — do **not** assign to the function name as in VB.
- Optional parameters: `Optional x As Integer = 0`.
- Varargs: `Param As Variant` array as the last parameter.

## Operators and strings

- Arithmetic: `+ - * / \ MOD ^`; `DIV` is integer division, `MOD` remainder.
- Comparison: `= <> < > <= >=`; string concatenation: `&` ( **`+` is numeric only** ).
- Logical: `AND OR NOT XOR`; short-circuit: `AND IF`, `OR IF`.
- String literal escaping uses backslash (`"\""` for a quote), **not** VB's doubled quote.
- `&` concatenation, `&` before a literal marks it translatable: `Message.Info(("Text"))`.
- Strings are UTF-8; `Len`/`Mid` count characters. Use UTF-8-aware functions (`UCase$`, `Left$`) when dealing with multibyte text.

## Error handling

```gambas
Try DangerousCall()
If Error Then
  Print Error.Text
Endif

' or structured:
Try
  ...
Catch
  ...
Finally
  ...
End Try
```

Use `Try`, `Catch`, `Finally`, `Error`, `Assert` instead of VB's `On Error Goto`. There is **no `GoTo`-based** error flow.

## Events

- Handler naming: `ControlName_EventName` (e.g. `Button1_Click`) or `Form_Open`, `Form_Close`.
- Event handlers take **no parameters**; read `Mouse.X`, `Key.Code`, `Last`, etc. from global objects.
- Control groups: create controls with `New Button(Me) As "Group"`, one handler `Group_Click()` serves them all; `Last` is the sender.
- `Stop Event` cancels an event (replaces VB's `Cancel` argument).

Verified example from the official source tree:

```
' Gambas class file

Private aButtons[13] As Button

Public Sub Form_Open()
  Dim i As Integer
  Me.Center
  For i = 1 To 12
    aButtons[i] = New Button(Me) As "Buttongroup"
    With aButtons[i]
      .X = (i - 1) * 60
      .Y = 10
      .Text = i
    End With
  Next
End

Public Sub Buttongroup_Click()
  tbNumber.Text = tbNumber.Text & Last.Text
End
```

## Built-in collections

`Collection`, `Array` (dynamic), `Vector`, `Matrix`, `Queue`, `Stack` — see `/wiki/lang/collection` and `/wiki/lang/array`. A `Collection` is keyed by string and unordered; iterate with `For Each`.

## File and process I/O

```gambas
Dim h As File
h = Open "/path/file" For Read
  Print #h, ...
Close #h

Shell "ls -l" To output        ' runs via shell
Exec ["git", "status"] To out  ' direct exec, no shell
```

- Use `Open ... For Read/Write/Append`, `Seek`, `Eof`, `Close`.
- `Shell` uses a shell; `Exec` runs a program directly with an argument array. Prefer `Exec` for untrusted input.
- `gb.net.curl` provides `HttpClient`/`FtpClient`; `gb.util.web` provides `JSON.Encode`/`Decode`.

## Components worth knowing

| Component | Provides |
| --- | --- |
| `gb.gui` / `gb.qt5` / `gb.gtk3` | GUI toolkit |
| `gb.form` | common form controls and dialogs |
| `gb.net` | networking base |
| `gb.net.curl` | `HttpClient`, `FtpClient` |
| `gb.util.web` | JSON encode/decode (`JSON.Encode`) |
| `gb.image` | image handling |

Declare each in `.project` as `Component=<key>` on its own line. Do not use `Requires=`.

## VB/VBA migration traps (quick list)

- Gambas uses real **pixels**; VB uses **twips**.
- Form controls are **private by default**; VB controls are typically public.
- `.form` and `.class` are **separate files**; VB keeps them in `.frm`.
- `Str$`, `Val`, `CStr` are localization-sensitive.
- `+` never concatenates strings; use `&`.
- No `On Error Goto`, no `GoSub`, no `Mid$` as an lvalue, no colon as a statement separator.
- `DoEvents` → `Wait`; `MsgBox` → `Message.Info`; `End` (quit program) → `Quit`.
- Some VB constructs and controls have no direct Gambas equivalent — verify component availability before migrating.

Full list: https://gambaswiki.org/wiki/doc/diffvb (中文: `?l=zh`).
