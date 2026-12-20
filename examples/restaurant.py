from arabic_shop_ai import ShopProfile, build_video_script_prompt
shop = ShopProfile("مطعم الحرمين", "سوهاج", "مطعم مشويات")
print(build_video_script_prompt(shop, "كفتة مشوية", 20))
