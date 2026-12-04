# -*- coding: utf-8 -*-

import logging
from functools import wraps

from bika.lims.api import get_request
from zope.i18nmessageid import MessageFactory

from {{cookiecutter.__dotted_name}}.interfaces import {{cookiecutter.__layer_iface}}

PRODUCT_NAME = "{{cookiecutter.__dotted_name}}"
PROFILE_ID = "profile-{}:default".format(PRODUCT_NAME)
UNINSTALL_PROFILE_ID = "profile-{}:uninstall".format(PRODUCT_NAME)

messageFactory = MessageFactory(PRODUCT_NAME)
logger = logging.getLogger(PRODUCT_NAME)


def is_installed():
    """Returns whether the add-on is installed or not
    """
    request = get_request()
    return {{cookiecutter.__layer_iface}}.providedBy(request)


def check_installed(default_return):
    """Decorator to prevent the function to be called if product not installed

    :param default_return: value to return if not installed
    """
    def is_installed_decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not is_installed():
                return default_return
            return func(*args, **kwargs)
        return wrapper
    return is_installed_decorator


def initialize(context):
    """Initializer called when used as a Zope 2 product
    """
    logger.info("*** Initializing {{cookiecutter.__dotted_name.upper()}} package ***")
