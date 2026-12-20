import pytest
from arabic_shop_ai import ShopProfile, build_caption_prompt, build_video_script_prompt, build_offer_prompt

shop = ShopProfile("حلويات النور", "سوهاج", "حلويات")

def test_caption_contains_shop_and_product():
    out = build_caption_prompt(shop, "كنافة", "طازة كل يوم")
    assert "حلويات النور" in out and "كنافة" in out

def test_video_scene_count():
    assert "عدد المشاهد: 4" in build_video_script_prompt(shop, "كنافة", 20)

def test_video_rejects_bad_duration():
    with pytest.raises(ValueError):
        build_video_script_prompt(shop, "كنافة", 5)

def test_offer_deadline():
    assert "الخميس" in build_offer_prompt(shop, "خصم تجريبي", "الخميس")

def test_empty_name_rejected():
    with pytest.raises(ValueError):
        build_caption_prompt(ShopProfile("", "سوهاج", "حلويات"), "كنافة", "طازة")
