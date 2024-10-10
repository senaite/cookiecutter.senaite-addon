# {{ cookiecutter.project_name }}

{{cookiecutter.short_description}}


## How to install {{cookiecutter.project_name}}?

This package contains a [Buildout](https://www.buildout.org/en/latest/) configuration that can be used to setup a fully working SENAITE environment.

!!! note

    It is not possible to install {{cookiecutter.__dotted_name}} via [`pip`](https://pip.pypa.io/en/stable/)!


### Extract the contents of this package

``` shell
$ unzip {{cookiecutter.__dotted_name}}-X.X.X.zip
$ cd {{cookiecutter.__dotted_name}}-X.X.X
```

## Prepare a Python virtual environemnt

Prepare a Python 2.7 [virtualenv](https://virtualenv.pypa.io/en/latest):

``` shell
$ virtualenv python2.7
```

!!! info

    SENAITE still requires [Python 2.7](https://github.com/senaite/senaite.core/blob/2.x/P8_UPGRADE_GUIDE.md)!
    Therefore, if you no longer have Python 2.7 on your computer, you should install it using [pyenv](https://github.com/pyenv/pyenv#readme).


Activate the virtual environment:

``` shell
$ source python2.7/bin/activate

$ python -V
Python 2.7.18

$ which python
./python2.7/bin/python
```

## Install required Python dependencies

Install the dependencies

```
$ pip install -r requirements.txt
```

## Install system dependencies

SENAITE depends on several libraries that need to be installed on the system.

Here is an example on how to install these dependencies on a Debian system:

``` shell
$ sudo apt install build-essential
$ sudo apt install python2.7 python2.7-dev
$ sudo apt install libxml2 libxml2-dev libxslt1.1 libxslt1-dev
$ sudo apt install libffi-dev libcairo2 libpango-1.0-0 libgdk-pixbuf2.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0
$ sudo apt install zlib1g zlib1g-dev
```



## Run Buildout

```
$ which buildout
{{cookiecutter.__dotted_name}}-X.X.X/python2.7/bin/buildout

$ buildout -c buildout.cfg
```


## Start your SENAITE instance and install {{cookiecutter.project_name}}

Run your new installed SENAITE instance in foreground mode:





## Building the contained documentation

The documentation for this package is created with [mkdocs.org](https://www.mkdocs.org).


### Used Plugins

- [mkdocs_simple_plugin](https://www.althack.dev/mkdocs-simple-plugin/latest/mkdocs_simple_plugin/plugin)
  Used to fetch the `README.md` files inside the codebase packages.


### Setup procedure

Install mkdocs in a Python 3.x environment

``` shell
pip install -r docs-requirements.txt
```

### Helpful Commands

* `mkdocs build` - Build the documentation site.
* `mkdocs serve` - Start the live-reloading docs server.
* `mkdocs -h` - Print help message and exit.
