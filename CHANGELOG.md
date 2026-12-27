# Changelog

All notable changes to `simaptic-pack-powershell-code-execution` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.3]

### Fixed

- Every module loads on Simaptic CE. In 1.0.1, 6 of its 25 modules were skipped at
  install, because they import the old `empire` package.

## [1.0.1]

### Changed

- `invoke_ntsd` builds its launcher with `stagergenv2.generate_launcher` instead of instantiating the core `multi_launcher` stager template; the generated launcher is unchanged. A failed generation now raises `ModuleValidationException` (the template raised `StagerGenerationException`). Needed so core can rename the stager templates.

### Removed

- The redundant `Agent` option from the module YAMLs (#3). The server injects it at task-creation time, so module usage does not change.

## [1.0.0]

### Added

- Initial release: the `powershell-code-execution` modules, split from Empire core.
