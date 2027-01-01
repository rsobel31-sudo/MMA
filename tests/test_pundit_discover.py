from mma_predictor import pundit_history as PH


class Refusing:
    """A fetcher whose current-month Bleacher sitemap is refused and whose earlier months list one staff-picks article."""

    def get(self, url, **kw):
        if url.endswith(PH.date.today().strftime("%Y-%m")):
            raise OSError("HTTP Error 403: Forbidden")
        return "<loc>https://bleacherreport.com/articles/1-ufc-300-staff-predictions</loc>"


def test_bleacher_skips_a_refused_month():
    since = (PH.date.today() - PH.timedelta(days=40)).isoformat()
    arts = PH.discover(Refusing(), "bleacher", since)
    assert arts and all(a["outlet"] == "Bleacher Report" for a in arts)
