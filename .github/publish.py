"""Publish a clean documentation commit. Never tag the temporary asset commit."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

REPO = "DDNA-Engineering/Spear-SIL-public"
ROOT = Path("sdk-inbox")
API = f"repos/{REPO}/releases"


def run(*cmd):
    return subprocess.check_output(cmd, text=True).strip()


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    require(os.environ["GITHUB_REPOSITORY"] == REPO, "Wrong repository")
    match = re.fullmatch(
        r"sdk-inbox/(verify|publish)-(v[0-9]+\.[0-9]+\.[0-9]+(?:-rc[0-9]+)?)-[0-9a-f]{16}",
        os.environ["GITHUB_REF_NAME"],
    )
    require(match, "Invalid transfer ref")
    mode, tag = match.groups()
    version = tag[1:]
    target = run("git", "rev-parse", "HEAD^")
    require(not run("git", "ls-tree", target, "--", str(ROOT)), "Target contains inbox")
    names = [
        f"SPEAR-SDK-{version}-{edition}.zip"
        for edition in ("Ethernet-HaLow", "Ethernet")
    ]
    expected = sorted(names + [n + ".sha256" for n in names])
    changes = run("git", "diff", "--name-only", target, "HEAD").splitlines()
    require(
        changes == sorted(f"{ROOT}/{n}" for n in expected),
        "Unexpected transfer contents",
    )
    files = [ROOT / n for n in expected]
    require(
        all(f.is_file() and not f.is_symlink() for f in files), "Expected regular files"
    )
    hashes = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    for name in names:
        require(
            (ROOT / (name + ".sha256")).read_bytes()
            == f"{hashes[name]}  {name}\n".encode(),
            "Checksum mismatch",
        )
    entries = run(
        "gh",
        "api",
        API + "?per_page=100",
        "--paginate",
        "--jq",
        ".[] | [.tag_name, .id] | @tsv",
    )
    ids = [
        row.split("\t")[1] for row in entries.splitlines() if row.split("\t")[0] == tag
    ]
    require(len(ids) <= 1, "Duplicate tag")
    prerelease = "-rc" in version
    if ids:
        rid = ids[0]
    else:
        require(mode == "publish", "Verification needs an existing release")
        url = f"https://github.com/{REPO}/releases/download/{tag}/"
        body = (
            f"Free SPEAR SDK and SIL for Windows and Linux x86-64. "
            f"Choose [Ethernet + HaLow]({url}{names[0]}) or [Ethernet only]({url}{names[1]}). "
            "Both editions simulate both network links.\n\n"
            "Verify the matching SHA-256 file and extract the named SDK ZIP. "
            "GitHub's automatic source archives contain the public website and release tooling only.\n\n"
            f"[Quick start](https://github.com/{REPO}/tree/{tag}#quick-start) · "
            "[Developer downloads](https://ddna-engineering.github.io/Spear-SIL-public/)\n\n"
            "Check the included radio profile and applicable approvals before transmitting. "
            "The SIL estimates compute timing. Confirm performance on hardware."
        )
        rid = run(
            "gh",
            "api",
            API,
            "-f",
            "tag_name=" + tag,
            "-f",
            "target_commitish=" + target,
            "-f",
            "name=SPEAR SDK + SIL " + tag,
            "-f",
            "body=" + body,
            "-F",
            "draft=true",
            "-F",
            "prerelease=" + str(prerelease).lower(),
            "--jq",
            ".id",
        )
    endpoint = API + "/" + rid

    def inspect():
        release = json.loads(run("gh", "api", endpoint))
        require(
            release["tag_name"] == tag and release["prerelease"] == prerelease,
            "Release type mismatch",
        )
        assets = release["assets"]
        require(len(assets) == len({a["name"] for a in assets}), "Duplicate assets")
        for a in assets:
            require(
                a["name"] in hashes
                and a["state"] == "uploaded"
                and a["digest"] == "sha256:" + hashes[a["name"]],
                "Existing assets differ. Use a new version.",
            )
        return release["draft"], set(expected) - {a["name"] for a in assets}

    draft, missing = inspect()
    if draft:
        require(mode == "publish", "Verification never changes releases")
        for name in sorted(missing):
            run("gh", "release", "upload", tag, str(ROOT / name), "--repo", REPO)
        require(not inspect()[1], "Incomplete draft")
        run(
            "gh",
            "api",
            "-X",
            "PATCH",
            endpoint,
            "-f",
            "target_commitish=" + target,
            "-F",
            "draft=false",
            "--jq",
            ".html_url",
        )
    require(inspect() == (False, set()), "Release is incomplete")
    print(f"Verified all four public assets for {tag}")


if __name__ == "__main__":
    main()
