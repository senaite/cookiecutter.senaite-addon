#!/usr/bin/env python

import os


project_path = os.path.realpath(os.path.curdir)
project_slug = os.path.split(project_path)[1]
namespace = project_slug.split(".")[0]
package_name = project_slug.split(".")[1]
package_path = os.path.join(project_path, namespace, package_name)


def remove_project_file(filepath):
    os.remove(os.path.join(project_path, filepath))


def remove_package_file(filepath):
    os.remove(os.path.join(package_path, filepath))


if __name__ == "__main__":
    pass
