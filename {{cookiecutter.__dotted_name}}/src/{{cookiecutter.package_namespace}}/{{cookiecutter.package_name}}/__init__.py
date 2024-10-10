# -*- coding: utf-8 -*-

import logging

from zope.i18nmessageid import MessageFactory

PRODUCT_NAME = "{{cookiecutter.__dotted_name}}"
PROFILE_ID = "profile-{}:default".format(PRODUCT_NAME)
UNINSTALL_PROFILE_ID = "profile-{}:uninstall".format(PRODUCT_NAME)

messageFactory = MessageFactory(PRODUCT_NAME)
logger = logging.getLogger(PRODUCT_NAME)


def initialize(context):
    """Initializer called when used as a Zope 2 product
    """
    logger.info("*** Initializing {{cookiecutter.package_namespace.upper()}}.{{cookiecutter.package_name.upper()}} package ***")
