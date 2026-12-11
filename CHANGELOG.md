# Changelog

All notable changes to **BeatAPI/gpt-image-3-comfyui** are documented in this file.

## [1.2.0] - 2026-12-08

### Updated
- Linked directly to BeatAPI's newly launched **[Nano Banana 3.0 API page](https://beatapi.io/gpt-image-2-6-api)** and deep-dive release guide **[GPT Image 3 (Aurora) Leaks & Release Watch — BeatAPI Analysis](https://beatapi.io/blog/gpt-image-3-aurora-leaks)**.
- Added verified `@google/genai` 3.8.0 & `google-genai` 3.8.0 capability matrix (512–8K & custom pixel sizes, native `TRANSPARENT` PNG, layered `SVG_LAYERING`, batch `UPSCALE`, and `BASE_IMAGE` + `MASK` edits).
- Refreshed hero SVG banner and GitHub repository homepage/topics.

## [1.1.0] - 2026-12-08

### Added
- Custom vector hero banner (`assets/banner.svg`) and model-specific production Prompt & Workflow Cookbook.
- Community standards suite (`CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`).
- Production workflow documentation, parameter reference, and verified packaging checks.

## [1.0.0] - 2026-12-08

### Added
- Initial release integrating **GPT Image 3 (Aurora) / GPT Image 3** (default live BeatAPI route `gpt-image-2.6-flare-beta`) against `POST https://api.beatapi.io/v1/images/tasks`, `GET /v1/tasks/{task_id}`, and `POST /v1/files`.
- Automated GitHub Actions CI (`.github/workflows/ci.yml`) validating build and test suite on every push.
