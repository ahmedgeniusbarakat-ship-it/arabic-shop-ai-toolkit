from dataclasses import dataclass

@dataclass(frozen=True)
class ShopProfile:
    name: str
    city: str
    category: str
    audience: str = "زبائن الحي"
    tone: str = "مصري بسيط وودود"
    def validate(self):
        for field in ("name", "city", "category"):
            if not getattr(self, field).strip():
                raise ValueError(f"{field} is required")

def _require(value: str, field: str) -> None:
    if not value or not value.strip():
        raise ValueError(f"{field} is required")

def build_caption_prompt(shop: ShopProfile, product: str, benefit: str) -> str:
    shop.validate(); _require(product, "product"); _require(benefit, "benefit")
    return f"""اكتب كابشن قصير بالعامية المصرية لمحل {shop.name} في {shop.city} ({shop.category}).
المنتج: {product}. الفايدة: {benefit}. الجمهور: {shop.audience}. الأسلوب: {shop.tone}.
ابدأ بهوك في أول سطر، اذكر فايدة واحدة واضحة، واختم بدعوة واحدة للتواصل. ممنوع وعود مبالغ فيها أو أسعار غير مؤكدة."""

def build_video_script_prompt(shop: ShopProfile, product: str, seconds: int = 20) -> str:
    shop.validate(); _require(product, "product")
    if seconds < 10 or seconds > 60:
        raise ValueError("seconds must be between 10 and 60")
    scenes = max(3, round(seconds / 5))
    return f"""اكتب سكريبت فيديو عمودي {seconds} ثانية لمحل {shop.name} في {shop.city}.
المنتج: {product}. عدد المشاهد: {scenes}، كل مشهد 5 ثوانٍ تقريبًا وحركة كاميرا واحدة.
هوك في أول ثانيتين، تعليق صوتي بالعامية المصرية، بلا نص داخل الصورة، وبلا ادعاءات غير مؤكدة."""

def build_offer_prompt(shop: ShopProfile, offer: str, deadline: str) -> str:
    shop.validate(); _require(offer, "offer"); _require(deadline, "deadline")
    return f"""صيغ عرضًا واضحًا لمحل {shop.name}: {offer}. آخر موعد: {deadline}.
اذكر ماذا يحصل عليه العميل، السعر إن كان مؤكدًا فقط، وطريقة الطلب، في 5 أسطر بالعامية المصرية."""
