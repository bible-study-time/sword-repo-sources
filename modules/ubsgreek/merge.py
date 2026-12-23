"""UBSGreek: the UBS Dictionary of New Testament Greek as TEI entries.

The merge is shared with UBSHebrew (modules/ubs.py); see MODULE.md for the
rules.
"""

from modules import ubs


def merge(module_dir, config):
    return ubs.merge("greek", module_dir, config, "UBSGreekNTDic-v1.0-en.JSON")
