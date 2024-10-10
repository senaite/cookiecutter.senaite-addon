# -*- coding: utf-8 -*-

from Products.CMFPlone.utils import get_installer
from senaite.impress.interfaces import ITemplateFinder
from zope.component import getUtility

from {{cookiecutter.__dotted_name}}.tests.base import SimpleTestCase
from {{cookiecutter.__dotted_name}}.interfaces import {{cookiecutter.__layer_iface}}


class TestSetup(SimpleTestCase):
    """Test Setup
    """

    def test_is_addon_installed(self):
        qi = get_installer(self.portal)
        self.assertTrue(qi.is_product_installed("{{cookiecutter.__dotted_name}}"))

    def test_browser_layer_active(self):
        self.assertTrue({{cookiecutter.__layer_iface}}.providedBy(self.request))

    def test_custom_report_templates(self):
        finder = getUtility(ITemplateFinder)
        record = {}
        for resource in finder.resources:
            if resource.get("name") == "{{cookiecutter.__dotted_name}}":
                record = resource
        self.assertTrue(len(record.get("contents", [])) > 0)

    def test_jsonapi_registered(self):
        endpoint = "{{cookiecutter.__dotted_name}}/version"
        response = self.get_json(endpoint)
        self.assertEquals(response.get("version"), "{{cookiecutter.version}}")


def test_suite():
    from unittest import TestSuite
    from unittest import makeSuite
    suite = TestSuite()
    suite.addTest(makeSuite(TestSetup))
    return suite
