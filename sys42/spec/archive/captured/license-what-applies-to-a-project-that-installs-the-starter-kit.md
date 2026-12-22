# License: what applies to a project that installs the Starter Kit

GitHub issue https://github.com/systems42-org/systems42/issues/226, opened by pgerstbach on 19 December 2026, copied on 22 December 2026 with its two comments and two related comments from pull request https://github.com/systems42-org/systems42/pull/235.

Both repositories are licensed in two parts (#85): code under MIT, everything
else under CC BY-SA 4.0. The Starter Kit copies CC BY-SA files into a user's
repository: `AGENTS.md`, the templates, anchors and the metamodel. Open is what
this means for the user's own requirements wiki.

**Questions**
1. Is a wiki page written from a CC BY-SA template a derivative work, so that
   a company's specification would have to be CC BY-SA too? If not, we should
   say so explicitly.
2. Do we want an explicit exception or a separate license for what ships
   (e.g. templates and the schema under MIT or CC0), keeping CC BY-SA for the
   method docs and our own wikis?
3. Does the Starter Kit ZIP carry the license files and the attribution it
   needs, and does the install manifest record them?

**To do**
- [ ] Decide 1–3 (maintainers), record as a decision record
- [ ] State the answer in the README, Getting Started and the LICENSE files
      of both repositories
- [ ] Check the release ZIP and the installed project for the license files

GitHub shows the license as "NOASSERTION" because of the two parts; that is
expected and not part of this issue.

## Comments on issue 226

### pgerstbach, 20 December 2026, 11:47 UTC

https://github.com/systems42-org/systems42/issues/226#issuecomment-7886122144

Related: #235 moved the method content from CC BY-SA 4.0 to CC BY 4.0. I have doubts about part of that, see my comment there: https://github.com/systems42-org/systems42/pull/235#issuecomment-7882490163

In short, for the questions here:

- **What users create** (question 1): their wikis and filled-in templates should stay as free as possible, with no conditions from our licence. I agree with #235 on that.
- **The metamodel** (question 2): it builds on req42 and arc42, which stay CC BY-SA 4.0. I think the metamodel should keep ShareAlike, so that anyone who develops it further shares their version under the same terms.
- **`sys42/custom/`**: a project's own conventions, stereotypes and templates are its own work, like `sys42/spec/`, and should belong to the project without conditions. Only the READMEs we ship there are ours. Today `LICENSE` counts `sys42/custom/` as method content, and `ABOUT-SYSTEMS42.md` only says that `sys42/spec/` belongs to the project. An extension someone wants to give back can still come to us through `harvest`, and then falls under the metamodel's licence.

That means drawing the line in `LICENSE`: `sys42/method/` with ShareAlike, `sys42/custom/` and `sys42/spec/` free. We should record the decision and its reason as a decision record.

@gernotstarke, I've assigned this to you so we can decide it together.

### gernotstarke, 20 December 2026, 13:40 UTC

https://github.com/systems42-org/systems42/issues/226#issuecomment-7887734504

@pgerstbach proposal, agreed with your three points:

| What | Licence |
|---|---|
| Code (scripts, launcher, `maintainer/`, dashboard) | MIT |
| The method: everything else we ship (`sys42/method/`, the `sys42-` skills, the managed `AGENTS.md` block) | CC BY-SA 4.0 |
| A project's `sys42/spec/` and `sys42/custom/` | the project's own, no conditions |

Three sentences in `LICENSE`, `ABOUT-SYSTEMS42.md`, README and Getting Started:

1. **Your content is yours**, also when written from our templates. We do not treat it as an adaptation.
2. **Change the method inside your organisation as you like.** Nothing has to be published.
3. **If you pass a changed method on to others**, name Systems42 and use the same licence.

This drops CC BY and the per-file exception for req42 and arc42 again: two licences, one rule by folder, the same in both repositories.

The Starter Kit ships the licence with it: one `sys42/method/LICENSE` with the rule above and the MIT text, which MIT requires to travel with the scripts.

Then a decision record, and CON-002 follows.

## Related comments on pull request 235

### pgerstbach, 20 December 2026, 07:17 UTC

https://github.com/systems42-org/systems42/pull/235#issuecomment-7882490163

@gernotstarke @Hruschka

I'm not sure about this change anymore, at least for the metamodel.

Content people create with Systems42, including filled-in templates, should stay as free as possible. I fully agree with that part.

My concern is the further development of the metamodel itself. It builds on the frameworks: its types, relations and rules follow req42 and arc42, which `metamodel/frameworks/` describes, and those stay CC BY-SA 4.0. I think the metamodel should keep ShareAlike too, so that anyone who develops it further shares their version under the same terms.

Can we look at this again? The reason for the change isn't recorded yet either: CON-002 and ISS-001 still name CC BY-SA with the old reasoning.

### gernotstarke, 20 December 2026, 07:43 UTC

https://github.com/systems42-org/systems42/pull/235#issuecomment-7882807302

my reason for removing -sharealike- (SA) was the potential issues companies could have, that might hinder them from using or applying.

The SA-license is imho somewhat difficult to understand or interpret in that sense. I wanted to make it absolutely clear that "your content remains your content, you never need to publish or open-source it"...

If you can express that in the license explanation or at best highlight in the original CC license, the better.
