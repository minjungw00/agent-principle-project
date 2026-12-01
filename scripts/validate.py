"""Validate repository structure and the portable skills-only package inputs."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ("plugin.json", ".claude-plugin/plugin.json", "gemini-extension.json")
VERSION = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)")
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"{path}: duplicate key {key}")
            result[key] = value
        return result

    require(path.is_file() and not path.is_symlink(), f"Missing regular file: {path}")
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    require(isinstance(data, dict), f"{path}: expected a JSON object")
    return data


def validate_manifests(root, tag):
    manifests = [read_json(root / path) for path in MANIFESTS]
    plugin = manifests[0]
    for path, manifest in zip(MANIFESTS, manifests):
        for field in ("name", "version", "description"):
            value = manifest.get(field)
            require(isinstance(value, str) and value.strip(), f"{path}: missing {field}")
            require(value == plugin.get(field), f"{path}: inconsistent {field}")
    require(plugin.get("$schema") == SCHEMA, "Unsupported portable plugin schema")
    require(SKILL_NAME.fullmatch(plugin["name"]) and len(plugin["name"]) <= 64,
            "Invalid plugin name")
    require(VERSION.fullmatch(plugin["version"]), "Expected a major.minor.patch version")
    require(plugin.get("license") == manifests[1].get("license") == "MIT",
            "MIT license must match in both plugin manifests")
    author = plugin.get("author")
    require(isinstance(author, dict) and isinstance(author.get("name"), str)
            and author["name"].strip(), "Missing plugin author")
    require(manifests[1].get("author") == author, "Claude author mismatch")
    repo = plugin.get("repository")
    require(isinstance(repo, str) and repo.startswith("https://github.com/"),
            "Expected GitHub repository URL")
    require(manifests[1].get("repository") == repo, "Claude repository mismatch")
    require(tag is None or tag == "v" + plugin["version"], "Tag/version mismatch")

    codex = read_json(root / ".agents/plugins/marketplace.json")
    claude = read_json(root / ".claude-plugin/marketplace.json")
    for catalog in (codex, claude):
        require(isinstance(catalog.get("name"), str) and catalog["name"].strip(),
                "Missing marketplace name")
        items = catalog.get("plugins")
        require(isinstance(items, list) and len(items) == 1
                and isinstance(items[0], dict) and items[0].get("name") == plugin["name"],
                "Marketplace must reference the canonical plugin")
    require(codex["name"] == claude["name"], "Marketplace name mismatch")
    source = codex["plugins"][0].get("source")
    require(isinstance(source, dict) and source.get("source") == "url"
            and source.get("url") == repo + ".git"
            and isinstance(source.get("ref"), str) and source["ref"].strip(),
            "Invalid Codex marketplace source")
    require(claude["plugins"][0].get("source") == "./", "Invalid Claude plugin root")
    return plugin


def validate_skills(root):
    directory = root / "skills"
    require(directory.is_dir() and not directory.is_symlink(), "Missing skills directory")
    skills, members = set(), []
    for entry in sorted(directory.iterdir()):
        if entry.name == "README.md" and entry.is_file() and not entry.is_symlink():
            continue
        require(entry.is_dir() and not entry.is_symlink(), f"Unexpected entry: {entry}")
        path = entry / "SKILL.md"
        require(path.is_file() and not path.is_symlink(), f"Missing SKILL.md: {entry}")
        match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z",
                         path.read_text(encoding="utf-8"), re.DOTALL)
        require(match, f"{path}: missing YAML frontmatter")
        metadata = yaml.safe_load(match[1])
        require(isinstance(metadata, dict), f"{path}: invalid metadata")
        name, description = metadata.get("name"), metadata.get("description")
        require(isinstance(name, str) and name == entry.name and len(name) <= 64
                and SKILL_NAME.fullmatch(name), f"{path}: invalid skill name")
        require(isinstance(description, str) and 0 < len(description) <= 1024
                and description.strip(), f"{path}: invalid description")
        require(match[2].strip(), f"{path}: empty instructions")
        skills.add(path.relative_to(root).as_posix())
        for member in sorted(entry.rglob("*")):
            relative = member.relative_to(entry)
            require(not member.is_symlink(), f"Symlinks are not packaged: {member}")
            require(all(not p.startswith(".") and p != "__pycache__" for p in relative.parts),
                    f"Hidden/generated skill member: {member}")
            if member.is_file():
                members.append(member)
            else:
                require(member.is_dir(), f"Unexpected skill member: {member}")
    require(skills, "No skills found")
    methods = (root / "METHODS.md").read_text(encoding="utf-8")
    index = (directory / "README.md").read_text(encoding="utf-8")
    for document, prefix, pattern in (
        (methods, "", r"\((skills/[^/()]+/SKILL\.md)\)"),
        (index, "skills/", r"\(([^/()]+/SKILL\.md)\)"),
    ):
        links = [prefix + path for path in re.findall(pattern, document)]
        require(len(links) == len(skills) and set(links) == skills,
                "Each skill must appear exactly once in METHODS.md and skills/README.md")
    return skills, members


def heading_ids(path):
    ids, counts = set(), {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            slug = re.sub(r"[^\w\- ]", "", match[1].lower()).replace(" ", "-")
            count = counts.get(slug, 0)
            ids.add(slug if count == 0 else f"{slug}-{count}")
            counts[slug] = count + 1
    return ids


def validate_links(root):
    documents = sorted(root.glob("*.md"))
    for directory in ("profiles", "skills"):
        documents.extend(sorted((root / directory).rglob("*.md")))
    for path in documents:
        content = path.read_text(encoding="utf-8")
        content = re.sub(r"(?ms)^[ \t]*(\x60{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$", "", content)
        for match in re.finditer(r"\[[^\]\n]+\]\(([^)\n]+)\)", content):
            link = urlsplit(match[1])
            if link.scheme or link.netloc:
                continue
            target = (path.parent / unquote(link.path)).resolve() if link.path else path
            require(target.is_relative_to(root) and target.exists(),
                    f"{path.relative_to(root)}: broken local link {match[1]}")
            if link.fragment and target.is_file() and target.suffix.lower() == ".md":
                require(unquote(link.fragment) in heading_ids(target),
                        f"{path.relative_to(root)}: unknown heading {match[1]}")


def validate(root=ROOT, tag=None):
    root = root.resolve()
    plugin = validate_manifests(root, tag)
    license_path = root / "LICENSE"
    require(license_path.is_file() and not license_path.is_symlink(), "Missing LICENSE")
    license_text = license_path.read_text(encoding="utf-8")
    require(license_text.startswith("MIT License\n")
            and "Copyright (c)" in license_text
            and "The above copyright notice" in license_text, "Expected MIT license text")
    skills, members = validate_skills(root)
    validate_links(root)
    for path in sorted((root / ".github/workflows").glob("*.yml")):
        workflow = yaml.safe_load(path.read_text(encoding="utf-8"))
        require(isinstance(workflow, dict) and "on" in workflow and "jobs" in workflow,
                f"{path}: invalid workflow structure")
    print(f"Validated {plugin['name']} {plugin['version']}: {len(skills)} skills, "
          "manifests, license, local links and workflow YAML.")
    return plugin, [root / "plugin.json", license_path, *members]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="Require this release tag to match the manifest version.")
    args = parser.parse_args()
    try:
        validate(tag=args.tag)
    except (ValueError, OSError, yaml.YAMLError) as error:
        parser.exit(1, f"Validation failed: {error}\n")
