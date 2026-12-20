import argparse
from .prompts import ShopProfile, build_caption_prompt, build_video_script_prompt

def main():
    p = argparse.ArgumentParser(description="Arabic shop AI prompt generator")
    p.add_argument("--name", required=True); p.add_argument("--city", required=True)
    p.add_argument("--category", required=True); p.add_argument("--product", required=True)
    p.add_argument("--benefit", default="جودة تستاهل التجربة")
    p.add_argument("--kind", choices=["caption", "video"], default="caption")
    a = p.parse_args()
    shop = ShopProfile(a.name, a.city, a.category)
    print(build_caption_prompt(shop, a.product, a.benefit) if a.kind == "caption" else build_video_script_prompt(shop, a.product))

if __name__ == "__main__":
    main()
