import unittest
from scout import load_catalog, select
class Tests(unittest.TestCase):
    def setUp(self): self.c=load_catalog()
    def ids(self, **kw): return [x["id"] for x in select(self.c,**kw)]
    def test_default(self): self.assertEqual(self.ids(),["reclaim"])
    def test_unknown_country(self): self.assertEqual(self.ids(country="DE"),[])
    def test_cash_user(self): self.assertEqual(self.ids(payment="fiat"),[])
    def test_cash_partner(self): self.assertEqual(self.ids(payment="fiat",party="partner"),["reclaim"])
    def test_marketplace_held(self): self.assertEqual(self.ids(use="agent_marketplace"),[])
    def test_marketplace_research(self): self.assertEqual(self.ids(use="agent_marketplace",show_research=True),["agenthansa"])
    def test_credits_distinct(self): self.assertEqual(self.ids(use="domains",payment="credits",show_research=True),["way2api"])
    def test_usage_paid_not_signup(self):
        o=select(self.c,use="domains",show_research=True)[0]
        self.assertEqual(o["partner_commission"]["trigger"],"successful_billable_call_only")
        self.assertFalse(o["is_conditional_fit"])
    def test_research(self):
        self.assertEqual(len(self.ids(show_research=True)),5)
        for o in select(self.c,show_research=True):
            self.assertTrue(o["sources"])
            for source in o["sources"]: self.assertTrue(source["url"].startswith("https://"))
    def test_invalid_country(self):
        with self.assertRaises(ValueError): select(self.c,country="France")
if __name__=="__main__": unittest.main()
