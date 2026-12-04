# -*- coding: utf-8 -*-

import pkg_resources
from senaite.jsonapi import url_for
from senaite.jsonapi.v1 import add_route

from {{cookiecutter.__dotted_name}} import PRODUCT_NAME

URL_KEY = "{{cookiecutter.__dotted_name}}.jsonapi.version"


def get_version():
    """Return the version of the installed package
    """
    return pkg_resources.get_distribution(PRODUCT_NAME).version


@add_route("/{{cookiecutter.__dotted_name}}/version", URL_KEY, methods=["GET"])
def version(context, request):
    """Version endpoint at @@API/senaite/v1/{{cookiecutter.__dotted_name}}/version
    """
    return {
        "url": url_for(URL_KEY),
        "version": get_version(),
        "license": "{{cookiecutter.license}}",
        "copyright": "{{cookiecutter.__year}}, {{cookiecutter.company_name}}",
    }
