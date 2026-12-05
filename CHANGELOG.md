# Changelog

All notable changes to `empire-pack-powershell-code-execution` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.1]

### Changed

- `invoke_ntsd` builds its launcher with `stagergenv2.generate_launcher` instead of instantiating the core `multi_launcher` stager template; the output is unchanged. Needed so core can rename the stager templates.

## [1.0.0]

### Added

- Initial release: the `powershell-code-execution` modules, split from Empire core.
