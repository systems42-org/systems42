# Requirements for the method's types and templates

Inspired by [meta#77](https://github.com/systems42-org/meta/issues/77)
(Rethink types, templates, stereotypes and notation). Selected by Peter
Gerstbach, 2026-12-01.

1. **Every fact in one place.** Today a type's fields are stated twice
   (`fields:` on the type page and in the template), and authoring guidance is
   spread over template comments and headings. For example: a maintainer adds
   a field to a type; they change at most a few files, and the lint names
   every one they forgot.
2. **Understandable for maintainers.** The metamodel is hard to understand.
   Whoever wants to know what a type is, what its page looks like and which
   rules apply finds each of them in one read, at a predictable place.
3. **Safe evolution of derived projects.** A restructure of the method reaches
   existing projects through `sync` without overwriting their changes or
   losing their language setting.
4. **Stereotypes are checked.** The lint flags a field used on the wrong
   stereotype (e.g. a vision with `metric`), and flags a stereotype that
   changes neither fields nor body sections as a plain classification.
5. **Translatable.** A new language is made by copying the English files and
   translating them. To be detailed later, from
   [meta#65](https://github.com/systems42-org/meta/issues/65).
6. **Small agent context.** An agent loads only what its task needs; the
   context it loads does not grow with things that do not concern its task
   (for example, the number of languages the product supports). Where
   possible, Systems42 should also work with smaller models that have smaller
   context windows.

## Parts of the product involved

- **Metamodel:** the type, relation, framework and notation pages under
  `_system/metamodel/`, together with the page templates.
- **Metamodel lint:** `_system/scripts/metamodel-lint.py`, which checks the
  metamodel, the templates and, later, their translations for consistency.
- **Product export and sync:** `_system/scripts/new-project.sh` with `new` and
  `sync`, its allow-list and its migrations for derived projects.

Today only the dashboard is described as a part of the product.
