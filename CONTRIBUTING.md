# Contributing to TrapGuard AI

Start with a small issue describing the training decision you want to improve. Include the browser, viewport, expected outcome and reproduction steps using fictional data. Keep sensitive security details out of public issues.

For a proposed change, keep the application self-contained, preserve keyboard access and responsive layouts, and clearly label simulation behavior. Avoid tracking, live credentials, real decoys or external requests. Include only work you are authorized to share.

Run `python test.py` as described in the README. Check both desktop and mobile layouts, including the dialog. For visual changes, attach a screenshot from a clean browser profile with no private information. Describe test results and remaining limitations in the pull request.

Contributions are provided under the [MIT License](LICENSE). The embedded Geist font retains its separate SIL Open Font License 1.1.

## First pull request

[Pick one of 15 scoped tasks](docs/start-here.md) for a concrete starting point and test.

[Import errors](https://github.com/yelgoo/TrapGuard/issues/3) · [Restart a drill](https://github.com/yelgoo/TrapGuard/issues/4)

1. Check the issue for existing work. Describe a small change in English or German.
2. Fork the repository, create a branch and reproduce the problem. Open studio.html directly for the editor or index.html for the simulator.
3. Make one focused change. Check mobile width and keyboard navigation. For browser tests use a Python virtual environment and run:

    ```sh
    python -m pip install playwright
    python -m playwright install chromium
    python test.py
    python browser_test.py
    ```

4. Open a pull request linking the issue. Include the steps you tested and what remains uncertain. Remove personal data from examples and check commit attribution before pushing.

Prefer testing? [Leave one observation](https://github.com/yelgoo/TrapGuard/issues/1) using a made-up example. GitHub comments are public.
