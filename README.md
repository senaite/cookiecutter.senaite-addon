# Cookiecutter SENAITE Addon

This package provides a [Cookiecutter](https://github.com/cookiecutter/cookiecutter)
project template to create an installable and configurable SENAITE Add-on.


## Installation

A Python 3.x environment is required to run cookiecutter:

``` shell
$ python3
Python 3.12.6 (main, Sep  6 2024, 19:03:47) [Clang 15.0.0 (clang-1500.3.9.4)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

We use this Python interpreter to generate a virtualenv:

``` shell
$ virtualenv -p python3 python3.12
$ source python3.12/bin/activate
```

Finally, we install the requirements:

``` shell
$ pip install -r requirements.txt
```

## Usage

Generate a new SENAITE Add-on in the output directory:

``` shell
$ cookiecutter . -o <output-directory> 
```

### Use options to avoid prompts

The cookiecutter will ask a lot of questions.
You can use some of its options to avoid repeatedly entering the same values.

#### `--no-input`

You can use the [`--no-input`](https://cookiecutter.readthedocs.io/en/latest/cli_options.html#cmdoption-cookiecutter-no-input) option to make the cookiecutter not prompt for parameters and only use `cookiecutter.json` file content.


#### `--replay` and `--replay-file`

You can use the options [`--replay`](https://cookiecutter.readthedocs.io/en/latest/cli_options.html#cmdoption-cookiecutter-replay) and [`--replay-file`](https://cookiecutter.readthedocs.io/en/latest/cli_options.html#cmdoption-cookiecutter-replay-file) to not prompt for parameters and only use information entered previously or from a specified file.
See [Replay Project Generation](https://cookiecutter.readthedocs.io/en/latest/advanced/replay.html) in the cookiecutter documentation for more information.


## Keeping the template in sync with senaite.starter

The template is generated from [senaite.starter](https://github.com/senaite/senaite.starter),
the reference add-on: the same package with its names replaced by
cookiecutter variables. Change the starter, not the template, and then
regenerate the template from a checkout of the starter:

``` shell
$ bin/sync-from-starter ../senaite.starter
```

The script takes over every file git tracks in the starter, puts the
variables in and removes template files the starter no longer has. The
template keeps its own `docs/CHANGES.md`. Lines that still name the starter
after the replacement are reported.

To verify the template, render it with the default values and compare it
with the starter:

``` shell
$ bin/sync-from-starter --check ../senaite.starter
```

It lists the files that differ and exits non-zero if there are any.
