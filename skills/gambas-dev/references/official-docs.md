# Official Gambas documentation — online index & lookup

The bundled references cover what an AI agent needs for the edit→compile→run→fix loop. For anything beyond that (an exact keyword's semantics, a component's class/method list, a version-specific behaviour), consult the **official wiki**, which is authoritative and continuously updated.

## Official sites

| Resource | URL | Notes |
| --- | --- | --- |
| Main documentation index | https://gambaswiki.org/wiki/doc | All guides, howtos, FAQs, sorted by name |
| **Language reference index** | https://gambaswiki.org/wiki/lang | Every keyword, datatype, function, statement |
| Component reference index | https://gambaswiki.org/wiki/comp | Every component and its classes |
| Developer docs (C API, internals) | https://gambaswiki.org/wiki/dev | Only needed for writing native components |
| Source code (GitLab) | https://gitlab.com/gambas/gambas/ | Authoritative source; examples under `app/examples/` |
| Bug tracker | https://gambaswiki.org/bugtracker | Compiler/runtime quirks |

## Chinese translations

The wiki has a **complete Chinese translation** for most pages. Append `?l=zh` to any URL:

```
https://gambaswiki.org/wiki/lang/type?l=zh        # 数据类型
https://gambaswiki.org/wiki/doc/diffvb?l=zh        # 与 Visual Basic 的区别
https://gambaswiki.org/wiki/doc/project-structure?l=zh
```

Notes:
- Some Chinese pages lag behind the English original; the page itself says `*The english page is more recent.*` when that is the case. **Trust English for version-specific details.**
- Add `&nh=` to suppress the navigation header when you want a clean page for scraping: `?l=zh&nh=`.

## High-value pages for AI agents

### Language reference (`/wiki/lang/<keyword>`)

Use these directly when a keyword's exact behaviour matters — do not guess.

| Topic | URL |
| --- | --- |
| Datatypes (Boolean…Pointer, arrays) | https://gambaswiki.org/wiki/lang/type |
| Variable declaration | https://gambaswiki.org/wiki/lang/vardecl |
| Array declaration / built-in arrays | https://gambaswiki.org/wiki/lang/arraydecl · /lang/array |
| Built-in collections | https://gambaswiki.org/wiki/lang/collection |
| String operations & UTF-8 | https://gambaswiki.org/wiki/lang/stringop |
| Arithmetic / logic / assignment operators | https://gambaswiki.org/wiki/lang/arithop · /lang/logicop · /lang/assignop |
| Operator precedence | https://gambaswiki.org/wiki/lang/evalorder |
| If / Select Case / For / For Each / Do / While | https://gambaswiki.org/wiki/lang/if · /lang/case · /lang/for · /lang/foreach · /lang/do · /lang/while |
| Try / Catch / Finally / Error handling | https://gambaswiki.org/wiki/lang/try · /lang/catch · /lang/finally · /lang/error |
| Method / property / event declaration | https://gambaswiki.org/wiki/lang/methoddecl · /lang/propdecl · /lang/eventdecl |
| Special methods (`_New`, `_Get`, `_Call`…) | https://gambaswiki.org/wiki/lang/special |
| `New` / `Me` / `Super` / object model | https://gambaswiki.org/wiki/lang/new · /lang/me · /doc/object-model |
| `Exec` / `Shell` / `Open` / streams | https://gambaswiki.org/wiki/lang/exec · /lang/shell · /lang/open |
| Event loop / `Wait` / `Watch` | https://gambaswiki.org/wiki/lang/eventloop · /lang/wait · /lang/watch |
| Reserved-word-safe identifiers | https://gambaswiki.org/wiki/lang/resident |

### Guides (`/wiki/doc/<page>`)

| Topic | URL |
| --- | --- |
| Getting started | https://gambaswiki.org/wiki/doc/start |
| **Differences from Visual Basic** | https://gambaswiki.org/wiki/doc/diffvb |
| Project directory structure | https://gambaswiki.org/wiki/doc/project-structure |
| Compiler reference | https://gambaswiki.org/wiki/doc/compiler |
| Headless build / compile howto | https://gambaswiki.org/wiki/howto/compiling |
| Components & version compatibility | https://gambaswiki.org/wiki/doc/compat |
| Installation from packages | https://gambaswiki.org/wiki/doc/packages |
| Unit testing | https://gambaswiki.org/wiki/doc/unittesting |
| Scripting | https://gambaswiki.org/wiki/doc/scripting |
| Localization & translation | https://gambaswiki.org/wiki/doc/locale |
| Packaging your project | https://gambaswiki.org/wiki/howto/packageyourapp |
| Naming conventions | https://gambaswiki.org/wiki/doc/convnaming |
| Gambas object model | https://gambaswiki.org/wiki/doc/object-model |
| Interpreter limits | https://gambaswiki.org/wiki/doc/limit |
| Frequently asked questions | https://gambaswiki.org/wiki/doc/faq |

## On-demand lookup workflow

When you hit something the bundled references do not cover:

1. Build the URL from the patterns above (`/wiki/lang/<lowercase-keyword>` or `/wiki/doc/<page>`).
2. Add `?l=zh` if a Chinese answer is preferable, but cross-check against English for exact semantics.
3. Fetch the page with your client's web tool (or `python scripts/fetch_official_doc.py <path>`).
4. Apply what you learned, then **always verify with a real `gbc3` compile** — documentation can describe a newer version than the one installed.

## Local source tree as a second authority

If the machine has the Gambas source checked out (e.g. `D:/code/gambas/gambas-src`), use it:

- `app/examples/` — real, compilable `.project` / `.form` / `.class` samples for almost every control and language feature.
- `comp/src/` — authoritative behaviour for built-in components.
- This beats any documentation when you need an exact, version-matched example: **an example that ships with the installed source is guaranteed to compile against that version.**
