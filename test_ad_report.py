import tempfile
import unittest

from ad_report import load, report


def write(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8-sig")
    with f:
        f.write(text)
    return f.name


class AdReportTest(unittest.TestCase):
    def test_adds_up_rows_skips_totals_and_ranks_by_cost_per_purchase(self):
        path = write('Ad name,Amount spent (USD),Impressions,Link clicks,Purchases\n'
                     'A,10,"1,000",20,\nA,10,1000,20,1\nB,10,1000,10,2\n,30,3000,50,3\n')
        rows = report(load(path))
        self.assertEqual([r["ad"] for r in rows], ["B", "A"])
        a = rows[1]
        self.assertEqual((a["spend"], a["cpm"], a["ctr"], a["cpc"], a["cpp"]), (20, 10, 2, 0.5, 20))

    def test_missing_results_are_unknown_not_free(self):
        rows = report(load(write("Ad name,Amount spent (USD),Impressions\nA,5,100\n")))
        self.assertIsNone(rows[0]["cpc"])
        self.assertIsNone(rows[0]["cpp"])

    def test_wrong_export_is_rejected(self):
        with self.assertRaises(ValueError):
            load(write("Campaign name,Reach\nA,5\n"))


if __name__ == "__main__":
    unittest.main()
