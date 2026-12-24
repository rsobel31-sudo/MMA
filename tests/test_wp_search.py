from mma_predictor import news


def test_blocked_outlets_are_not_searched_but_their_feeds_are_read():
    assert not set(news.SEARCHABLE) & set(news.SEARCH_BLOCKED)
    assert set(news.SEARCH_BLOCKED) <= set(news.FEEDS)
