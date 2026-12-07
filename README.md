<p align="center">
  <img src="https://raw.githubusercontent.com/winartodev/odoo-vscode/winarto/odoo-enhance/images/banner.png" alt="Odoo Enhance">
</p>

<h4 align="center">A language server that reads your Odoo project the way Odoo does: Python, XML, CSV and JS as one graph.</h4>

**Odoo Enhance** is a fork of the official Odoo extension. It bundles a Rust language server (`odoo_ls_server_enhance`) and adds features Odoo developers use every day: rename across Python and XML, auto-import, completion inside XML data files, XPath checking in inherited views, and more.

## Why Odoo Enhance

| | Official extension | Odoo Enhance |
|---|:---:|:---:|
| Completion, hover, definition, diagnostics for Python | ✅ | ✅ |
| **Rename** model / field / XML ID across Python, XML and CSV | | ✅ |
| **Auto-import** of Python names | | ✅ |
| **Completion in XML** data and view files (XML IDs, models, fields, Selection keys) | | ✅ |
| **XPath** completion, definition and validation in inheriting views | | ✅ |
| **Domains** as strings or lists, in Python and XML views | | ✅ |
| Method override completion and **go to overridden method** | | ✅ |
| Go to implementation for `_inherit` descendants | | ✅ |
| `ir.config_parameter`, context keys, `decimal.precision`, `@http.route` | | ✅ |
| `__manifest__.py` completion and diagnostics | | ✅ |
| Dedicated **semantic colors** for models, fields, methods, XML IDs and modules | | ✅ |
| `odoo.conf` read automatically | | ✅ |
| Validation of opened files only, for faster indexing | | ✅ |

## Features

### Navigate and refactor

- **Rename symbol** (`F2`) for models, fields and XML IDs. Usages are updated in Python (attributes, domains, `related`, `depends`, `comodel_name`, `env[...]`), XML, CSV and strings. Symbols outside the workspace, ambiguous symbols and names already taken are refused.
- **Go to overridden method**: on a `def` line, jump to the method of the same name further down the MRO.
- **Go to implementation** on a model name or method: lands on the classes (or overrides) that extend it through `_inherit`, in module load order.
- **References and go to definition** for the keys of `ir.config_parameter`, context keys, `decimal.precision` names, and XML IDs in Python strings, CSV and XML.
- **Workspace symbols** for HTTP routes.

### Write faster

- **Auto-import**: type a name that is not imported yet. The suggestion adds the `from ... import ...` line, merged into an existing import of the same module.
- **Override completion**: type a method name inside a model class. The signature, the `@api.model` / `@api.depends(...)` decorators and a `super()` call are inserted for you.
- **Typed lambdas**: the parameter of `filtered`, `mapped`, `sorted`, `grouped` and similar methods has the type of the recordset, so completion works inside the lambda.
- **Domains** on relational fields (string, list or tuple) and on `<filter>` / `<field>` in a view arch: field paths per segment, operators, and the values of Selection fields.
- **`ir.rule` context**: `user`, `company_ids` and `company_id` in `domain_force`.
- **`__manifest__.py`**: keys, `depends`, `auto_install`, `category` and hooks, with go to definition on hook names.

### XML that understands Odoo

- Completion of XML IDs (filtered by the model the attribute expects), model names, field names and Selection keys, even in a half-typed document.
- `ref('module.xml_id')` inside `eval=` and `search=`: definition, references, completion and diagnostics.
- **XPath in inheriting views**: tag and `@name` / `@string` completion from the parent view and its ancestors, go to the node in the parent view, and a warning when an expression matches nothing.

### Colors that mean something

Odoo strings get their own semantic token types, so you see what a string is at a glance.

| Token | Used for | Example |
|---|---|---|
| `odooModel` | model names | `'res.partner'` |
| `odooField` | fields, per segment | `'partner_id.name'` |
| `odooMethod` | methods | `compute='_compute_total'`, `<button name="...">` |
| `odooXmlId` | existing XML IDs | `'base.main_company'`, `groups="..."` |
| `odooModule` | modules | `depends=['sale']` |

A name is colored only when it exists, so an unknown model or field stands out. Change the colors with `editor.semanticTokenColorCustomizations`.

### Diagnostics

More than 150 diagnostic codes (`OLSxxxxx`) cover Python, XML, CSV, JS and manifests: unknown models, fields and XML IDs, invalid `@http.route` values, unknown `decimal.precision` names, missing hooks, XPath expressions that match no node, and more.

Validation runs on the files you open or edit, which keeps indexing short on large code bases. The command line tool still validates everything.

![Diagnostics picture](https://raw.githubusercontent.com/odoo/odoo-vscode/main/images/diagnostics.png "Diagnostics")

### Classic features

- Autocompletion, including model fields and smart string completion
  ![Autocompletion in self.env](https://raw.githubusercontent.com/odoo/odoo-vscode/main/images/autocompletion3.png "Autocompletion")
- Advanced hover and go to definition, even on string values
  ![Advanced Hover and GoToDefinition](https://raw.githubusercontent.com/odoo/odoo-vscode/main/images/advanced_hover_def.gif "Hover and definition")

## Getting started

1. Install the extension.
2. Open the folder that holds your `odoo.conf`.
3. Add an `odools.toml` next to it:

   ```toml
   [[config]]
   name = "default"
   odoo_path = "/path/to/odoo"
   ```

The `addons_path` of `odoo.conf` is read automatically and re-read when it changes, so `odools.toml` only needs overrides. `<odoo_path>/odoo/addons` is added for you, and missing paths are reported as diagnostics.

Run `Odoo Enhance: Show Server Configuration` to see what the server resolved. Run `Odoo Enhance: Restart Language Server` after you change it.

### Requirements

- Odoo 14+
- VS Code 1.125 or later

### Installed together

Python, Ruff, XML (Red Hat), Database Client and Even Better TOML.

## Build the .vsix yourself

The server lives in [odoo-ls](https://github.com/winartodev/odoo-ls), cloned next to this repository. From the `odoo-ls` directory:

```bash
make ext-package          # release server + .vsix for this platform
make ext-install-vsix     # install it into VS Code
```

`build_package.sh` builds the other platform targets.

## Credits

Built on the official [Odoo Language Server](https://github.com/odoo/odoo-ls) and [Odoo VS Code extension](https://github.com/odoo/odoo-vscode), licensed under LGPLv3.
