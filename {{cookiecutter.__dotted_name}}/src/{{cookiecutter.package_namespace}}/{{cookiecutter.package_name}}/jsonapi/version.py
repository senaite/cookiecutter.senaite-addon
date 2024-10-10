# -*- coding: utf-8 -*-

from senaite.jsonapi import url_for
from senaite.jsonapi.v1 import add_route

URL_KEY = "{{cookiecutter.__dotted_name}}.jsonapi.version"


@add_route("/{{cookiecutter.__dotted_name}}/version", URL_KEY, methods=["GET"])
def version(context, request):
    """Version endpoint at @@API/senaite/v1/{{cookiecutter.__dotted_name}}/version
    """
    return {
        "url": url_for(URL_KEY),
        "version": "{{cookiecutter.version}}",
        "date": "{% now 'utc', '%Y-%m-%d' %}",
        "license": "{{cookiecutter.license}}",
        "copyright": "{{cookiecutter.__year}}, {{cookiecutter.company_name}}",
    }
