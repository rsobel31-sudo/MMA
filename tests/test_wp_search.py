from mma_predictor import news


def test_blocked_outlets_are_not_searched_but_their_feeds_are_read():
    assert not set(news.SEARCHABLE) & set(news.SEARCH_BLOCKED)
    assert set(news.SEARCH_BLOCKED) <= set(news.FEEDS)


def test_fetcher_refuses_sites_that_disallow_claude_user(tmp_path):
    import urllib.robotparser

    from mma_predictor.sources.common import Fetcher

    f = Fetcher(tmp_path)
    for base, rules in {"https://optout.example": "User-agent: Claude-User\nDisallow: /\n\nUser-agent: *\nAllow: /\n",
                        "https://training.example": "User-agent: ClaudeBot\nDisallow: /\n\nUser-agent: *\nDisallow: /?s=\n"}.items():
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(rules.splitlines())
        f._robots[base] = rp
    assert not f.allowed("https://optout.example/feed/")
    assert f.allowed("https://training.example/feed/")  # a training-crawler block isn't about reads like ours
    assert not f.allowed("https://training.example/?s=Gane")
