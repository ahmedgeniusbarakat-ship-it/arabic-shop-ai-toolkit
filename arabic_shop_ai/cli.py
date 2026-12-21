import argparse
from .prompts import ShopProfile, build_caption_prompt, build_video_script_prompt, build_offer_prompt

def main(argv=None):
    p = argparse.ArgumentParser(description="Arabic shop AI prompt generator")
    p.add_argument("--name", required=True); p.add_argument("--city", required=True)
    p.add_argument("--category", required=True); p.add_argument("--product", default="")
    p.add_argument("--benefit", default="جودة تستاهل التجربة")
    p.add_argument("--offer", default=""); p.add_argument("--deadline", default="")
    p.add_argument("--seconds", type=int, default=20)
    p.add_argument("--audience", default="زبائن الحي")
    p.add_argument("--tone", default="مصري بسيط وودود")
    p.add_argument("--kind", choices=["caption", "video", "offer"], default="caption")
    a = p.parse_args(argv)
    shop = ShopProfile(a.name, a.city, a.category, audience=a.audience, tone=a.tone)
    try:
        if a.kind == "caption": out = build_caption_prompt(shop, a.product, a.benefit)
        elif a.kind == "video": out = build_video_script_prompt(shop, a.product, a.seconds)
        else: out = build_offer_prompt(shop, a.offer, a.deadline)
    except ValueError as e:
        p.error(str(e))
    print(out)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
