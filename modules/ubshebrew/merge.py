"""UBSHebrew: the UBS Dictionary of Biblical Hebrew as TEI entries.

The merge is shared with UBSGreek (modules/ubs.py); see MODULE.md for the
rules.
"""

from modules import ubs


def merge(module_dir, config):
    return ubs.merge("hebrew", module_dir, config, "UBSHebrewDic-v0.9.3-en.JSON")
