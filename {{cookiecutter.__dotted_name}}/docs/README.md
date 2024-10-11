# {{ cookiecutter.project_name }}

{{cookiecutter.short_description}}


## How to install {{cookiecutter.project_name}}?

This package contains a [Buildout](https://www.buildout.org/en/latest/) configuration that can be used to setup a fully working SENAITE environment.

!!! note

    It is not possible to install `{{cookiecutter.__dotted_name}}` via [`pip`](https://pip.pypa.io/en/stable/)!


### Extract the contents of this package

``` shell
$ unzip {{cookiecutter.__dotted_name}}-{{cookiecutter.version}}.zip
$ cd {{cookiecutter.__dotted_name}}-{{cookiecutter.version}}
```

### Prepare a Python 2.x virtual environemnt

Prepare a Python 2.7 [virtualenv](https://virtualenv.pypa.io/en/latest):

``` shell
$ virtualenv python2.7
```

!!! info

    SENAITE 2.x still requires [Python 2.7](https://docs.python.org/2/index.html)!
    Therefore, if you no longer have Python 2.7 on your computer, you should install it using
    [pyenv](https://github.com/pyenv/pyenv#readme):

    ```shell
    $ pyenv install 2.7.18
    ```

    Also read [this upgrade guide](https://github.com/senaite/senaite.core/blob/2.x/P8_UPGRADE_GUIDE.md) for our further plans to make SENAITE 3.x fully compatible with Python 3.


Activate the virtual environment:

``` shell
$ source python2.7/bin/activate

$ python -V
Python 2.7.18

$ which python
./python2.7/bin/python
```

### Install required Python dependencies

Install the dependencies

```
$ pip install -r requirements.txt
```

### Install system dependencies

SENAITE depends on several libraries that need to be installed on your system.

Here is an example on how to install these dependencies on a Debian system:

``` shell
$ sudo apt install build-essential
$ sudo apt install libxml2 libxml2-dev libxslt1.1 libxslt1-dev
$ sudo apt install libffi-dev libcairo2 libpango-1.0-0 libgdk-pixbuf2.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0
$ sudo apt install zlib1g zlib1g-dev
```


### Run Buildout

```shell
$ which buildout
{{cookiecutter.__dotted_name}}-{{cookiecutter.version}}/python2.7/bin/buildout

$ buildout -c buildout.cfg
```


### Start your SENAITE instance and install {{cookiecutter.project_name}}

Run your new installed SENAITE instance in foreground mode:


```shell
$ bin/instance fg
```

This will start up a single SENAITE instance on http://localhost:8080:

``` shell
...
2024-10-11 10:51:06,987 INFO    [Zope:45][MainThread] Ready to handle requests
Starting server in PID 4481.
Serving on http://localhost:8080
```

!!! tip

    You can hit `Ctrl+c` to stop the server


Opening this page will allow you to create a new SENAITE site in the database.


!!! note

    Please install `{{cookiecutter.__dotted_name}}` via the [SENAITE Add-on controlpanel](http://localhost:8080/senaite/@@overview-controlpanel)


## How to setup the development version SENAITE LIMS

To test the compatibility of {{cookiecutter.__dotted_name}} with the latest
SENAITE sources, you can run the `development.cfg` configuration:

```shell
$ which buildout
{{cookiecutter.__dotted_name}}-{{cookiecutter.version}}/python2.7/bin/buildout

$ buildout -c development.cfg
```

This will checkout the source distributions via [Git](https://git-scm.com) of
SENAITE and all the dependent add-ons into the `src` directory.

!!! note

    Remember to run the migration steps via the [SENAITE Add-on controlpanel](http://localhost:8080/senaite/prefs_install_products_form) if upgrading an existing database!


### Run the contained tests

The add-on ships with a testing infrastructure to run automated tests.

You can run the tests from with the buildout directory:

```shell
$ bin/test
...
  Ran 6 tests with 0 failures, 0 errors, 0 skipped in 2.003 seconds.
Tearing down left over layers:
  Tear down senaite.starter.tests.base.senaite.starter:SimpleTesting in 0.000 seconds.
  Tear down senaite.starter.tests.base.SimpleTestLayer in 0.009 seconds.
  Tear down plone.app.testing.layers.PloneFixture in 0.061 seconds.
  Tear down plone.testing.zope.Startup in 0.005 seconds.
  Tear down plone.testing.zca.LayerCleanup in 0.001 seconds.
```


## How to build the documentation?

The documentation for this package is created with [mkdocs.org](https://www.mkdocs.org).


### Requirements

A Python 3.x environment is required to run `mkdocs`:

``` shell
$ python3
Python 3.12.6 (main, Sep  6 2024, 19:03:47) [Clang 15.0.0 (clang-1500.3.9.4)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

### Setup procedure

We install `mkdocs` in a Python 3.x virtual environment:

``` shell
$ virtualenv -p python3 python3.12
$ source python3.12/bin/activate
```

Afterwards, we can intsall the `document-requirements.txt` to fetch all required packages:

``` shell
$ pip install -r documentation-requirements.txt
```

### Used Plugins

- [mkdocs_simple_plugin](https://www.althack.dev/mkdocs-simple-plugin/latest/mkdocs_simple_plugin/plugin)
  Used to fetch the documentation files located in the codebase.

- [mkdocs_material](https://squidfunk.github.io/mkdocs-material/getting-started)
  Documentation theme and additional and more.

- [mkdocstrings](https://github.com/mkdocstrings/mkdocstrings)
  Automatic documentation from sources


### Helpful Commands

* `mkdocs build` - Build the documentation site.
* `mkdocs serve` - Start the live-reloading docs server.
* `mkdocs -h` - Print help message and exit.
