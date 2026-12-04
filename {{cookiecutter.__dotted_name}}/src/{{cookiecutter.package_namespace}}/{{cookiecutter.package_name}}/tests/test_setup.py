# -*- coding: utf-8 -*-

import unittest

from bika.lims import api
from plone.behavior.interfaces import IBehavior
from Products.CMFPlone.utils import get_installer
from senaite.impress.interfaces import ITemplateFinder
from zope.component import getUtility
from zope.component import queryUtility

from {{cookiecutter.__dotted_name}}.content.sampletype import ISampleTypeSchemaExtender
from {{cookiecutter.__dotted_name}}.tests.base import SimpleTestCase
from {{cookiecutter.__dotted_name}}.interfaces import {{cookiecutter.__layer_iface}}
from {{cookiecutter.__dotted_name}}.jsonapi.version import get_version

BEHAVIOR_ID = ISampleTypeSchemaExtender.__identifier__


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

    def test_sampletype_behavior_registered(self):
        behavior = queryUtility(IBehavior, name=BEHAVIOR_ID)
        self.assertIsNotNone(behavior)

    def test_sampletype_behavior_assigned(self):
        fti = api.get_tool("portal_types").get("SampleType")
        self.assertIn(BEHAVIOR_ID, fti.behaviors)

    def test_jsonapi_registered(self):
        endpoint = "{{cookiecutter.__dotted_name}}/version"
        response = self.get_json(endpoint)
        self.assertEqual(response.get("version"), get_version())


def test_suite():
    suite = unittest.TestSuite()
    suite.addTest(unittest.makeSuite(TestSetup))
    return suite
