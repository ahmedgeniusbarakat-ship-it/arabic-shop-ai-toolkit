# Arabic Shop AI Toolkit

أدوات Python مفتوحة المصدر تساعد المحلات الصغيرة العربية على توليد برومبتات منظمة لكابشنات وفيديوهات قصيرة وعروض بالعامية المصرية، بلا وعود مبالغ فيها وبلا أسعار غير مؤكدة.

## Features
- Caption prompts with a hook, one clear benefit, and one call to action.
- Vertical short-video script prompts split into ~5-second scenes.
- Offer prompts with deadline and ordering instructions.
- Small CLI and tested pure-Python core (no runtime dependencies).

## Quick start
```bash
python -m arabic_shop_ai.cli --name "حلويات النور" --city "سوهاج" --category "حلويات" --product "كنافة" --kind caption
python -m pytest
```

## Roadmap
- More Arabic dialects and shop categories.
- Prompt templates for WhatsApp replies and product photos.
- Examples from real small-shop workflows (with permission).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests are welcome.

## License
MIT — see [LICENSE](LICENSE).
