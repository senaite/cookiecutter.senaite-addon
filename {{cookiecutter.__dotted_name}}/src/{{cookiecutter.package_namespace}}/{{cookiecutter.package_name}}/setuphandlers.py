# -*- coding: utf-8 -*-

from {{cookiecutter.__dotted_name}} import logger


def install(context):
    """Install handler
    """
    if context.readDataFile("{{cookiecutter.__dotted_name}}.txt") is None:
        return
    logger.info("Install handler [BEGIN]")
    portal = context.getSite()  # noqa
    logger.info("Install handler [DONE]")
