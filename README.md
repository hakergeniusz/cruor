# Cruor

**Cruor** (Latin for blood) is a native [Blood](https://github.com/anomalyco/blood)
rewrite of [tokei](https://github.com/XAMPPRocky/tokei): count your code,
quickly.

## Build

Requires Blood 0.0.26 (Clang 18+).

```sh
blood check
blood test --release
blood build --release cruor.main -o cruor
./cruor .
```

## Install

Prebuilt binaries are attached to the
[releases](https://github.com/hakergeniusz/cruor/releases):

- Linux x86_64: `cruor-0.1.1-x86_64-linux-gnu.tar.gz`
- Linux aarch64: `cruor-0.1.1-aarch64-linux-gnu.tar.gz`
- macOS arm64: `cruor-0.1.1-aarch64-macos.tar.gz`
- macOS x86_64: `cruor-0.1.1-x86_64-macos.tar.gz`
- Windows x86_64: `cruor-0.1.1-x86_64-windows.zip`

```sh
asset=cruor-0.1.1-x86_64-linux-gnu.tar.gz
curl -fL -o "$asset" "https://github.com/hakergeniusz/cruor/releases/download/v0.1.1/$asset"
tar -xzf "$asset"
install -Dm755 cruor-0.1.1/cruor ~/.local/bin/cruor
cruor .
```

## Usage

```sh
cruor [OPTIONS] [input]...

  -f, --files              print per-file statistics
  -l, --languages          list supported languages and extensions
  -s, --sort <column>      sort by files|lines|blanks|code|comments
  -r, --rsort <column>     reverse sort
  -t, --types <list>       only count comma-separated language names
  -e, --exclude <pattern>  ignore paths containing pattern
      --hidden             include hidden files and directories
  -n, --num-format <fmt>   plain|commas|dots|underscores
  -o, --output json        JSON output
      --streaming <fmt>    simple|json per-file stream
  -V, --version            print version
  -h, --help               print help
```

Examples:

```sh
cruor src
cruor --files -s code src
cruor -t Rust,Blood -o json .
cruor --streaming simple .
```

## Status and limitations

- 334 languages are included (tokei's language database plus Blood).
- Syntax counting handles blanks, line comments, multi-line comments (with
  nesting), string literals and literate languages.
- Respects `.gitignore`, `.tokeignore` and `.ignore` files (disable with
  `--no-ignore`); hidden files and `.git`/`.hg`/`.svn` directories are skipped
  unless `--hidden`.
- Embedded languages: Markdown fenced code blocks and Rust `///`/`//!` doc
  comments are extracted and reported as child rows with totals, matching
  tokei's terminal layout (including ANSI colors on a TTY and `NO_COLOR`).
- Output formats: terminal table, per-file stats, JSON and streaming rows.
- Remaining gaps: tokei config files (`tokei.toml`) and HTML/Jupyter
  embedding are not ported yet.

## License

Cruor is licensed under **MIT OR Apache-2.0** (see `LICENSE-MIT` and
`LICENSE-APACHE`), matching upstream tokei. See `NOTICE` for attribution.
