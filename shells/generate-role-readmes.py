#!/usr/bin/env python3
"""Generate README.md for Ansible roles that lack one, from facts in the role.

Usage: python3 shells/generate-role-readmes.py . [--write] [role ...]
Without --write it is a dry run. Existing READMEs are never overwritten.
"""
import os, re, sys
import yaml

DISPATCH = {"name", "include_tasks", "import_tasks", "when", "tags"}
VAR_RE = re.compile(r"{{\s*([A-Za-z_][A-Za-z0-9_]*)")
BUILTIN = {"ansible_facts", "item", "package", "inventory_hostname", "ansible_user",
           "ansible_env", "lookup", "hostvars", "groups", "omit", "playbook_dir", "role_path"}


def read(p):
    try:
        with open(p) as f: return f.read()
    except Exception: return ""


def load(p):
    try: return yaml.safe_load(read(p))
    except Exception: return None


def tasks_of(data):
    out = []
    for t in data if isinstance(data, list) else []:
        if isinstance(t, dict):
            out.append(t)
            for k in ("block", "rescue", "always"):
                out += tasks_of(t.get(k))
    return out


def role_name_of(v):
    if isinstance(v, dict): return v.get("name")
    if isinstance(v, str):
        m = re.search(r"name=([\w.-]+)", v)
        return m.group(1) if m else v.strip()


def role_facts(rd):
    td = os.path.join(rd, "tasks")
    f = {"platforms": [], "tasks": [], "package": None, "roles": [], "needs": [], "set": {}, "files": []}
    defined = set()
    for sub in ("defaults", "vars"):
        for fn in ("main.yaml", "main.yml"):
            d = load(os.path.join(rd, sub, fn))
            if isinstance(d, dict):
                defined |= set(d)
                f["set"].update({k: v for k, v in d.items() if v not in (None, "")})
    used = []
    if os.path.isdir(td):
        for fn in sorted(os.listdir(td)):
            if not fn.endswith((".yml", ".yaml")): continue
            text = read(os.path.join(td, fn))
            used += VAR_RE.findall(text)
            used += re.findall(r"\b([A-Z][A-Z0-9_]{2,})\b", "\n".join(
                str(t.get("when")) for t in tasks_of(load(os.path.join(td, fn))) if t.get("when")))
            ts = tasks_of(load(os.path.join(td, fn)))
            osname = os.path.splitext(fn)[0]
            real = [t for t in ts if set(t) - DISPATCH]
            if osname != "main" and real:
                f["platforms"].append(osname)
            for t in ts:
                sf = t.get("set_fact")
                if isinstance(sf, dict) and sf.get("package"): f["package"] = sf["package"]
                if isinstance(sf, str):
                    m = re.search(r"package=(\S+)", sf)
                    if m: f["package"] = m.group(1)
                for k in ("include_role", "import_role"):
                    if k in t: f["roles"].append(role_name_of(t[k]))
                n = t.get("name")
                if (isinstance(n, str) and set(t) - DISPATCH
                        and not any(k in t for k in ("include_role", "import_role"))):
                    f["tasks"].append(n)
                for t2 in (t.get("set_fact") or {}) if isinstance(t.get("set_fact"), dict) else {}:
                    defined.add(t2)
    meta = load(os.path.join(rd, "meta", "main.yaml")) or load(os.path.join(rd, "meta", "main.yml"))
    if isinstance(meta, dict):
        for d in meta.get("dependencies") or []:
            f["roles"].append(d.get("role", d.get("name")) if isinstance(d, dict) else str(d))
    f["needs"] = [v for v in dict.fromkeys(used) if v not in defined and v not in BUILTIN
                  and not v.startswith("ansible_")]
    for sub in ("files", "templates"):
        d = os.path.join(rd, sub)
        if os.path.isdir(d):
            for x in sorted(os.listdir(d)):
                p = os.path.join(d, x)
                if x.startswith(".") or (x == "main.yaml" and read(p).strip() in ("", "---")): continue
                f["files"].append(f"{sub}/{x}")
    f["roles"] = [r for r in dict.fromkeys(f["roles"]) if r and "{{" not in r]
    f["tasks"] = list(dict.fromkeys(f["tasks"]))
    return f


def playbooks_using(repo, role):
    pb = os.path.join(repo, "playbooks")
    pat = re.compile(r"(?:role|name)\s*[:=]\s*['\"]?" + re.escape(role) + r"['\"]?\s*(?:$|,|\s)|^\s*-\s+['\"]?" + re.escape(role) + r"['\"]?\s*$", re.M)
    return [fn for fn in sorted(os.listdir(pb)) if fn.endswith((".yml", ".yaml")) and pat.search(read(os.path.join(pb, fn)))]


def render(repo, role, f):
    out = [f"# {role}", "", "TODO: Add a short description. Use short sentences.", ""]
    if f["package"]: out += [f"Package: `{f['package']}`", ""]
    if f["tasks"]: out += ["## Tasks", ""] + [f"- {t}" for t in f["tasks"]] + [""]
    if f["platforms"]: out += ["## Platforms", ""] + [f"- {p}" for p in f["platforms"]] + [""]
    if f["needs"]: out += ["## Required variables", ""] + [f"- `{v}`" for v in f["needs"]] + [""]
    if f["set"]: out += ["## Defaults", ""] + [f"- `{k}`: `{v}`" for k, v in f["set"].items()] + [""]
    if f["roles"]: out += ["## Uses roles", ""] + [f"- `{r}`" for r in f["roles"]] + [""]
    if f["files"]: out += ["## Files", ""] + [f"- `{x}`" for x in f["files"]] + [""]
    out += ["## Usage", ""]
    pbs = playbooks_using(repo, role)
    if pbs:
        out += ["```shell"] + [f"bash ansible.sh playbooks/{p}" for p in pbs] + ["```", ""]
    else:
        out += ["```yaml", "- hosts: all", "  roles:", f"    - {role}", "```", ""]
    out += ["<!-- Generated from role contents. Edit freely. -->", ""]
    return "\n".join(out)


def main():
    repo = os.path.abspath(sys.argv[1])
    write = "--write" in sys.argv
    only = [a for a in sys.argv[2:] if not a.startswith("--")]
    rdir = os.path.join(repo, "playbooks", "roles")
    made = []
    for role in sorted(os.listdir(rdir)):
        rd = os.path.join(rdir, role)
        if not os.path.isdir(rd) or (only and role not in only): continue
        tgt = os.path.join(rd, "README.md")
        if os.path.exists(tgt): continue
        text = render(repo, role, role_facts(rd))
        made.append(role)
        if write:
            with open(tgt, "w") as fh: fh.write(text)
        elif only:
            print(f"===== {role}\n{text}")
    print(f"{'wrote' if write else 'would write'} {len(made)} READMEs", file=sys.stderr)


if __name__ == "__main__":
    main()
