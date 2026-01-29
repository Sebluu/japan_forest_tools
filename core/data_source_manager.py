# -*- coding: utf-8 -*-
"""
Japan Forest Tools - Data Source Manager
"""

from typing import Dict, List, Tuple


class DataSourceManager:
    """Manage data sources and availability."""

    PREFECTURES: Dict[str, str] = {
        "01": "北海道", "02": "青森県", "03": "岩手県", "04": "宮城県",
        "05": "秋田県", "06": "山形県", "07": "福島県", "08": "茨城県",
        "09": "栃木県", "10": "群馬県", "11": "埼玉県", "12": "千葉県",
        "13": "東京都", "14": "神奈川県", "15": "新潟県", "16": "富山県",
        "17": "石川県", "18": "福井県", "19": "山梨県", "20": "長野県",
        "21": "岐阜県", "22": "静岡県", "23": "愛知県", "24": "三重県",
        "25": "滋賀県", "26": "京都府", "27": "大阪府", "28": "兵庫県",
        "29": "奈良県", "30": "和歌山県", "31": "鳥取県", "32": "島根県",
        "33": "岡山県", "34": "広島県", "35": "山口県", "36": "徳島県",
        "37": "香川県", "38": "愛媛県", "39": "高知県", "40": "福岡県",
        "41": "佐賀県", "42": "長崎県", "43": "熊本県", "44": "大分県",
        "45": "宮崎県", "46": "鹿児島県", "47": "沖縄県",
    }

    # Prefectures with Forest Agency open data (verified on G-Spatial Information Center)
    RINNYA_AVAILABLE = [
        "09",  # 栃木県
        "14",  # 神奈川県
        "16",  # 富山県
        "25",  # 滋賀県
        "26",  # 京都府
        "27",  # 大阪府
        "28",  # 兵庫県
        "31",  # 鳥取県
        "34",  # 広島県
        "38",  # 愛媛県
        "39",  # 高知県
        "42",  # 長崎県
    ]

    def __init__(self):
        pass

    def get_prefectures(self) -> List[Tuple[str, str]]:
        """Get list of prefectures."""
        return [(code, name) for code, name in sorted(self.PREFECTURES.items())]

    def get_prefecture_name(self, code: str) -> str:
        """Get prefecture name by code."""
        return self.PREFECTURES.get(code, "")

    def get_available_data(self, pref_code: str) -> List[str]:
        """Get available data types for prefecture."""
        available = []

        # Forest Agency data (only tree_species available via CKAN API)
        if pref_code in self.RINNYA_AVAILABLE:
            available.append('tree_species')
            # Note: tile data (dchm, dem, cs_map, slope) not available via public API

        # National land information (available for all)
        available.extend([
            'national_forest',
            'forest_area',
            'road_network'
        ])

        return available

