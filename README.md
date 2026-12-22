# SICP in Eshkol — Local & Codespaces Starter

[![SICP in Eshkol](https://auth.sicp.eshkol.ai/api/badge/default.svg)](https://sicp.eshkol.ai/)
[![Starter Check](https://github.com/tsotchke/sicp-in-eshkol-starter/actions/workflows/check.yml/badge.svg)](https://github.com/tsotchke/sicp-in-eshkol-starter/actions/workflows/check.yml)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/tsotchke/sicp-in-eshkol-starter)

A GitHub Template for working through [SICP in Eshkol](https://sicp.eshkol.ai/) locally in Zed, VS Code, Neovim, or Emacs, or in GitHub Codespaces. It includes clean starter exercises across Chapters 1-5, a local verification script, and a live HMAC-signed progress badge from [sicp.eshkol.ai/account.html](https://sicp.eshkol.ai/account.html).

## Quickstart

### Option 1: Click "Use this template" or Open in Codespaces
Click **Use this template** above to create your own personal solutions repository, or click **Open in GitHub Codespaces** for a pre-configured browser IDE.

### Option 2: Run Locally with Native LLVM (`eshkol-run`)
```bash
# Install native Eshkol (macOS Homebrew)
brew install tsotchke/eshkol/eshkol

# List starter exercises and their browser workbench links
python3 scripts/check.py --list

# Run a single exercise locally
python3 scripts/check.py exercises/ch01/ex1_3.esk
```

## Live Progress Badge on Your README
Once you sign in at [sicp.eshkol.ai/account.html](https://sicp.eshkol.ai/account.html), copy your personal HMAC-signed Markdown badge and replace the default badge at the top of this README. It updates automatically as you complete exercises.

## Editor Support & Companion Resources
- **Zed Extension:** [tsotchke/zed-eshkol](https://github.com/tsotchke/zed-eshkol) (contributed by [@LJGz](https://github.com/LJGz))
- **Interactive Textbook & Browser Workbench (514 Exercises):** https://sicp.eshkol.ai
- **Interactive Essays (Autodiff, Exact Rationals, Recursion):** https://sicp.eshkol.ai/explore/
- **Gentle Warm-Up (*The Little Eshkoler*):** https://little.eshkol.ai
- **Eshkol Compiler & Language:** https://eshkol.ai · https://github.com/tsotchke/eshkol

## License
Starter scripts and template files are MIT licensed; SICP problem statements are adapted from Abelson, Sussman, and Sussman under CC BY-SA 4.0.
