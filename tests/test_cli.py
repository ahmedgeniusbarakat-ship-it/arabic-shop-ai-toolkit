import pytest
from arabic_shop_ai.cli import main

base = ["--name", "حلويات النور", "--city", "سوهاج", "--category", "حلويات"]

def test_cli_offer(capsys):
    assert main(base + ["--kind", "offer", "--offer", "خصم تجريبي", "--deadline", "الخميس"]) == 0
    assert "الخميس" in capsys.readouterr().out

def test_cli_video_options(capsys):
    main(base + ["--kind", "video", "--product", "كنافة", "--seconds", "30", "--audience", "أسر", "--tone", "خفيف"])
    assert "30 ثانية" in capsys.readouterr().out

def test_cli_caption_audience_tone(capsys):
    main(base + ["--product", "كنافة", "--audience", "طلاب", "--tone", "مرح"])
    out = capsys.readouterr().out
    assert "طلاب" in out and "مرح" in out

def test_cli_rejects_empty_offer():
    with pytest.raises(SystemExit):
        main(base + ["--kind", "offer"])
