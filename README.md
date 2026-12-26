Check one saved Czech account number with the CERTIS modulo-11 weights.

[![Checks](https://github.com/bde-labs/cz-account-check/actions/workflows/checks.yml/badge.svg)](https://github.com/bde-labs/cz-account-check/actions/workflows/checks.yml) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![Zero dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen) ![MIT](https://img.shields.io/badge/license-MIT-green)

## Quickstart

```sh
uvx --from git+https://github.com/bde-labs/cz-account-check cz-account-check samples/clean.txt
pipx install git+https://github.com/bde-labs/cz-account-check
python3 -B -m cz_account_check samples/clean.txt
```

```text
cz-account-check 19
```

## What it checks

The Czech National Bank CERTIS rules, Annex 1, version 9, secure each part of a client account number with modulo 11. The optional prefix is 1 to 6 digits. The account part is 1 to 10 digits. One hyphen separates them when a prefix is present. Counted from the right, positions 1 through 10 use weights 1, 2, 4, 8, 5, 10, 9, 7, 3, and 6. A part is secured when that weighted sum is divisible by 11. The account part must not be zero. An all-zero prefix is allowed.

`19` puts weight 1 on the rightmost digit and weight 2 on the digit beside it. The products are 9 and 2, rightmost digit first. The sum is 11, so it passes. The same account with leading zeros, `0000000019`, also passes, and the printed line keeps those zeros. `29` sums to 13 and fails. `000019-19` passes both parts. `000020-19` fails the prefix. `0` and `0000000000` fail as a zero account part even though their weighted sum is 0.

Pass output is one line, `cz-account-check` and the saved digits. Failure output is one line, `error` and a code: `bad-char`, `bad-length`, `bad-prefix`, `zero-account`, `bad-check`, `too-large`, or `unreadable`. Exit 0 is a pass, exit 1 is a failed check, and exit 2 is a usage error.

A copy of the failing sample:

```sh
python3 -B -m cz_account_check samples/bad-check.txt
```

```text
error bad-check
```

## Scope and non-goals

The tool reads one saved string and stops. It does not look up a bank code, keep a list of accounts, or read a payment file. A space and a slash are rejected characters, not separators. The weights are the printed row. They are not rebuilt from the annex footnote. An IBAN is out of scope.

## Contributing

Issues, fixtures, and pull requests are welcome. From this directory, run `bash check`. It uses the Python standard library and does not use the network.
