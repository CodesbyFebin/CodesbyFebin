# Profile v3 maintenance

The main README uses local, theme-specific SVG assets rather than depending on public image-card services. The custom hero and execution artwork are reproducible with `python3 profile-v3/make_hero.py`.

The existing contribution workflow is upgraded in place to refresh public GitHub metrics, a custom isometric skyline, DEV articles, and contribution animations every day. It runs on manual dispatch and relevant pushes. GitHub Actions authenticates GitHub requests using the automatic token; if GitHub denies contribution-calendar access, configure a least-privilege GitHub token with read access to public profile data as repository Actions secret `PROFILE_METRICS_TOKEN`. Do not commit tokens. Do not grant private-repository access solely for this public profile.

The workflow uses the upstream [Platane snake](https://github.com/Platane/snk) and [Pac-Man contribution graph](https://github.com/abozanona/pacman-contribution-graph) generators pinned to commits. No mock calendar is rendered. Before the first successful run, the metric artwork explicitly displays the dated supplied snapshot and contribution art displays a pending notice. On failures the last successfully generated assets remain; GitHub's workflow shows the failure. Daily automation uses the repository-scoped GitHub token for writes to main, not the optional metrics token.

Local regression checks: `python3 -m unittest discover -s profile-v3 -p 'test_*.py'` and XML validation of all SVGs. GitHub Actions runtime checks validate the generated SVGs before publishing.
