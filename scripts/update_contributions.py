#!/usr/bin/env python3
"""Keep CONTRIBUTIONS.md and resume.json in step with GitHub.

Daily job: counts PRs and issues USER opened in other people's repos,
updates totals, PR statuses (Under review / Merged / Closed) and adds rows
for new PRs. Hand-written wording, the bugs table and the security line are
left alone. Safe by default: on any API error or empty result it changes
nothing and exits non-zero.

Usage: python3 scripts/update_contributions.py [--dry-run]
Needs GITHUB_TOKEN (Actions) or a logged-in `gh` (laptop).
"""
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request

USER = os.environ.get("GH_USER", "beartester34")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTRIB = os.path.join(ROOT, "CONTRIBUTIONS.md")
RESUME = os.path.join(ROOT, "resume.json")
DRY = "--dry-run" in sys.argv


def token():
    t = os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()


def search(kind):
    """All items of kind 'pr' or 'issue' authored by USER outside USER's repos."""
    q = f"author:{USER} is:{kind} -user:{USER}"
    items, page = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": q, "per_page": 100, "page": page})
        req = urllib.request.Request(url, headers={
            "Authorization": f"Bearer {token()}",
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{USER}-profile-updater"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        if data.get("incomplete_results"):
            raise SystemExit("GitHub returned incomplete results; not touching files")
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def repo_of(item):
    return item["repository_url"].split("/repos/", 1)[1]


# PRs a maintainer landed as their own commit (GitHub shows them closed, not merged).
MERGED_VIA_COMMIT = {
    "https://github.com/BunnyWay/terraform-provider-bunnynet/pull/108",  # commit 80924b2
}


# Resource-list repos: a merged link there is a listing, not a code fix.
LISTING_REPOS = {"awesomedata/apd-core"}


def is_listing(item):
    repo = repo_of(item)
    return repo in LISTING_REPOS or repo.split("/", 1)[1].lower().startswith("awesome")


def status_of(pr):
    if pr.get("html_url") in MERGED_VIA_COMMIT:
        return "Merged"
    if pr.get("pull_request", {}).get("merged_at"):
        return "Merged"
    return "Closed" if pr["state"] == "closed" else "Under review"


def main():
    prs, issues = search("pr"), search("issue")
    if not prs:
        raise SystemExit("No PRs found; refusing to write zero counts")
    n_pr, n_is = len(prs), len(issues)
    n_proj = len({repo_of(i) for i in prs + issues})
    by_url = {p["html_url"]: p for p in prs}
    fixes = [p for p in prs if not is_listing(p)]
    n_merged = sum(status_of(p) == "Merged" for p in fixes)
    n_open = sum(status_of(p) == "Under review" for p in fixes)

    old_c = open(CONTRIB, encoding="utf-8").read()
    c = re.sub(r"\*\*\d+ pull requests and \d+ bug reports across \d+ projects\.\*\*",
               f"**{n_pr} pull requests and {n_is} bug reports across {n_proj} projects.**", old_c)

    lines, seen, last_pr_row = c.split("\n"), set(), None
    in_pr_section = False
    for i, ln in enumerate(lines):
        # Only the "## Pull requests" table holds my PRs; other sections may link
        # to other people's PRs and must not be touched or used as the insert point.
        if ln.startswith("## "):
            in_pr_section = ln.strip() == "## Pull requests"
            continue
        if in_pr_section and ln.startswith("|") and "/pull/" in ln:
            last_pr_row = i
            urls = re.findall(r"\((https://github\.com/[^)]+/pull/\d+)\)", ln)
            seen.update(urls)
            sts = {status_of(by_url[u]) for u in urls if u in by_url}
            if len(sts) == 1:
                cells = ln.split("|")
                cells[-2] = f" {sts.pop()} "
                lines[i] = "|".join(cells)
    new_rows = []
    for p in sorted(prs, key=lambda x: x["created_at"]):
        if p["html_url"] not in seen:
            title = p["title"].replace("|", "/")
            new_rows.append(f"| {repo_of(p).split('/')[1]} | — | {title} | "
                            f"[#{p['number']}]({p['html_url']}) | {status_of(p)} |")
    if new_rows:
        if last_pr_row is None:
            raise SystemExit("Pull request table not found; not touching files")
        lines[last_pr_row + 1:last_pr_row + 1] = new_rows
    c = "\n".join(lines)

    old_r = open(RESUME, encoding="utf-8").read()
    r = re.sub(r"\d+ pull requests and \d+ bug reports across \d+ projects",
               f"{n_pr} pull requests and {n_is} bug reports across {n_proj} projects", old_r)
    pr_state = ("Pull requests are under review." if n_merged == 0
                else f"{n_merged} merged, {n_open} under review.")
    r = re.sub(r"(Code fixes come with tests\. )(Pull requests are under review\.|\d+ merged, \d+ under review\.)",
               lambda m: m.group(1) + pr_state, r)
    json.loads(r)  # must stay valid JSON

    changed = c != old_c or r != old_r
    if changed:
        today = datetime.date.today()
        c = re.sub(r"Last updated: .*\.", f"Last updated: {today.day} {today:%B %Y}.", c)
    print(f"PRs {n_pr} (merged {n_merged}, open {n_open}), issues {n_is}, projects {n_proj}, "
          f"new rows {len(new_rows)}, changed {changed}")
    for row in new_rows:
        print("  +", row)
    if changed and not DRY:
        open(CONTRIB, "w", encoding="utf-8").write(c)
        open(RESUME, "w", encoding="utf-8").write(r)


if __name__ == "__main__":
    main()
