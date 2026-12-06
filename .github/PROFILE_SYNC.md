# Profile contribution sync

## Brand banners

`assets/hero-crt.gif` is the profile hero, referenced by both READMEs through
`raw.githubusercontent.com`. It replaced the earlier `hero-light.svg` /
`hero-dark.svg` pair, so there are no `#gh-light-mode-only` /
`#gh-dark-mode-only` fragments left to keep.

The tw mark geometry and palette now live in `assets/brand/`: `avatar.svg` is the
source of truth and the PNGs are rendered from it, so regenerate instead of
editing the SVG directly — see `assets/brand/README.md`.
`tests/test_brand_assets.py` guards the hero file, the mark geometry, palette,
viewBox and README wiring.

`README.md` is the English profile shown on the GitHub profile page;
`README.zh-CN.md` carries the Simplified Chinese version. The generator renders
English into the former and Chinese into the latter, so `build_files` maps
`README.md` to `'en'` and `README.zh-CN.md` to `'zh'`. Swapping that mapping
would write the Chinese table into the English profile.

The profile checks public pull requests daily, scheduled for 08:17 Asia/Shanghai
(00:17 UTC). GitHub may delay scheduled runs. Changes to the generator, tests, or
profile README also trigger a refresh. You can run it immediately from
[Refresh contributions](https://github.com/TryWorld2026/TryWorld2026/actions/workflows/update-contributions.yml).

The homepage summarizes merged public PRs contributed to external repositories
and shows the eight most recently merged PRs, ordered by merge time.
`CONTRIBUTIONS.md` contains the complete merged public PR list, with merged PRs to
your own repositories in a separate section. Counts, repository summaries, list
entries, and GitHub search links all follow this merged-only scope. Projects only
appear in the summary after their first merged contribution. These PR totals have
a different scope from GitHub's contribution calendar.

The generator follows the user's PR connection through every page, so it does
not depend on GitHub Search's first 1,000 results. It filters private repositories
before rendering. API errors, incomplete responses, invalid records, or missing
README markers stop the refresh and preserve the previous documents.

The workflow uses its built-in `GITHUB_TOKEN`. Only the refresh job on the original
repository's `main` branch has `contents: write`; pull-request runs only test the
generator. No personal access token or paid service is required. The bot stages
only `README.md`, `README.zh-CN.md`, and `CONTRIBUTIONS.md`.

When records do not change, there is no daily commit. The archive records its
verification month, producing one real verification update per month during quiet
periods. This provides regular repository activity for
[GitHub's scheduled-workflow inactivity rule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).

Keep the `CONTRIBUTIONS:START` and `CONTRIBUTIONS:END` markers in each README.
The text between them is generated; introductions, banners, navigation, technical
interests, and text outside the markers can be edited normally.

To check or refresh locally with Python 3.11+ and an authenticated GitHub CLI:

```sh
python -m unittest discover -s tests -v
python scripts/update_profile.py --user TryWorld2026
```
