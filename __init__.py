# -*- coding: utf-8 -*-
"""
Japan Forest Tools
日本の森林関連オープンデータのダウンロード・可視化QGISプラグイン
"""


def classFactory(iface):
    """Load JapanForestTools class.

    :param iface: A QGIS interface instance.
    :type iface: QgsInterface
    """
    from .plugin import JapanForestTools
    return JapanForestTools(iface)
