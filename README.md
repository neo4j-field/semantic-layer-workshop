# text2sql-workshop

Internal workshop delivery repo for the **Text2SQL with Neo4j** SE workshop. This repo contains all facilitator materials, lab guides, and references the [`text2sql-template`](https://github.com/neo4j-field/text2sql-template) lab code as a Git submodule.

---

## Getting Started

**Clone the repo with the submodule in one command:**

```bash
git clone --recurse-submodules https://github.com/neo4j-field/text2sql-workshop.git
```

> ⚠️ If you cloned without `--recurse-submodules` and `text2sql-template/` is empty, run:
> ```bash
> git submodule update --init --recursive
> ```

---

## Updating the Submodule

The `text2sql-template` submodule is pinned to a specific commit. To pull in the latest changes from the template repo:

```bash
# Pull latest from text2sql-template
git submodule update --remote text2sql-template

# Review what changed
git diff text2sql-template

# Commit the updated pointer
git add text2sql-template
git commit -m "chore: update text2sql-template submodule to latest"
git push origin main
```

> The workshop repo doesn't auto-sync with the template — this is intentional so that workshop delivery is always against a known stable version. Only update the submodule when you've verified the template changes are workshop-ready.

---

## Submodule Reference

| Field | Value |
|---|---|
| Repo | [neo4j-field/text2sql-template](https://github.com/neo4j-field/text2sql-template) |
| Visibility | Public (in future?) |
| Local path | `text2sql-template/` |
| Pinned to | See `.gitmodules` |