# Translate {{cookiecutter.project_name}} and SENAITE into your language

This guide explains how you can translate {{cookiecutter.project_name}} and SENAITE into your language.

## Setup

Please make sure you have [setup the development version SENAITE LIMS](/index.html#how-to-setup-the-development-version-senaite-lims).

This configuration installs the script `update_translations` into your `bin` folder.

```
$ bin/update_translations
Processing Domain {{cookiecutter.__dotted_name}}
{{cookiecutter.__dotted_name}}-{{cookiecutter.version}}/src/{{cookiecutter.package_namespace}}/{{cookiecutter.package_name}}/locales/en/LC_MESSAGES/{{cookiecutter.__dotted_name}}.po: 0 added, 0 removed
Processing Domain {{cookiecutter.__dotted_name}} [DONE]
Processing Domain senaite.core
Processing language en for Domain senaite.core
Processing Domain plone
Processing language en for Domain plone
```

This will fill the translation files located in the `locales` folder with all of the found translations strings of each domain:

``` shell
locales
├── en
│   └── LC_MESSAGES
│       ├── plone-override.po
│       ├── plone.po
│       ├── senaite.core-override.po
│       ├── senaite.core.po
│       └── senaite.starter.po
├── senaite.starter-manual.pot
└── senaite.starter.pot
```

!!! tip

    If you need another language to translate, e.g. German (`de`), you can simply recursively copy the `en` folder structure to `de`. Make sure the containing `*.po` files are empty and run the `update_translations` script again:
    
    ```shell
    $ cd src/{{cookiecutter.package_namespace}}/{{cookiecutter.package_name}}/locales
    $ cp -r en de
    $ for f in $(find de -name "*.po"); do
    \   echo "" > $f
    \ done
    $ cd ../../../..
    $ bin/update_translations
    ```


!!! tip
    You can use [POEDIT](https://poedit.net/) to edit the `*.po` files inside the language folder.
    
