"""0A 負責：資料存取層（repository.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：sample_db 裡有 1 號雨傘（圖書館）、2 號水壺（餐廳）、3 號雨傘（教室）。
"""
import pytest

import repository


# ---------------- 範例（老師提供）----------------
def test_add_item_returns_new_id(db):
    assert repository.add_item(db, "雨傘", "圖書館", "黑傘") == 1


def test_get_item_not_found_returns_none(db):
    assert repository.get_item(db, 99) is None


# ---------------- 第一輪：請從這裡開始加 ----------------
def test_add_item_with_empty_description(db):
    """案例 1：description 可以是 None，預設狀態與認領人要正確。"""
    new_id = repository.add_item(db, "手機", "體育館", None)
    assert new_id == 1

    item = repository.get_item(db, new_id)
    assert item["description"] is None
    assert item["status"] == "待認領"
    assert item["claimer"] is None

def test_find_items_by_category(sample_db):
    """案例 2：只依類別篩選，依編號排序，且只回傳三個欄位。"""
    result = repository.find_items(sample_db, category="雨傘")
    assert result == [
        {"id": 1, "category": "雨傘", "location": "圖書館"},
        {"id": 3, "category": "雨傘", "location": "教室"},
    ]

# ---------------- 第二輪：邊界與錯誤情況 ----------------


# ---------------- W12 第一輪 ----------------
def test_w12_category_stats_after_claim(sample_db):
    repository.mark_claimed(sample_db, 1, "小明")
    stats = {s["類別"]: s for s in repository.category_stats(sample_db)}
    assert stats["雨傘"]["總件數"] == 2
    assert stats["雨傘"]["已認領"] == 1
    assert stats["雨傘"]["待認領"] == 1
z
# ---------------- W12 第二輪 ----------------
@pytest.mark.parametrize("location, expected_ids", [
    ("圖書館", [1]),
    ("教室", [3]),
    ("操場", []),
])
def test_w12_find_items_by_location(sample_db, location, expected_ids):
    items = repository.find_items(sample_db, None, location)
    assert [it["id"] for it in items] == expected_ids